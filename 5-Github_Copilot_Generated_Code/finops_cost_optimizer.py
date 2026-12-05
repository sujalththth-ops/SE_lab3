"""
Multi-Cloud Asset Cost Optimization Portal — Core FinOps Domain Engine
Problem Statement #45 | Student: Sujal T H (PES1UG24CS476)

Implements:
- FR-001 / NFR-003: Multi-cloud billing CSV ingestion with schema validation & atomic rollback
- FR-002: Cost categorization by cloud provider, service, and project tag
- FR-003: Unattached storage volume detection (>= 7 days) & monthly savings estimation
- FR-004: Idle compute detection (< 5% CPU over 14 days) with fixes for STHKB-1, STHKB-2, STHKB-3
- FR-005: Monthly project budget monitoring & 80% Warning / 100% Critical breach alerts
- FR-007 / NFR-004: Asset remediation workflow with pre-flight IAM guard (STHKB-4) & audit log
"""

from __future__ import annotations

import csv
import io
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Dict, List, Optional, Set, Tuple


class CloudProvider(str, Enum):
    AWS = "AWS"
    AZURE = "AZURE"
    GCP = "GCP"


class UserRole(str, Enum):
    FINOPS_ANALYST = "FINOPS_ANALYST"
    CLOUD_ADMIN = "CLOUD_ADMIN"


class TelemetryStatus(str, Enum):
    OK = "OK"
    MISSING_AGENT = "MISSING_AGENT"
    API_DISABLED = "API_DISABLED"


class AssetFindingStatus(str, Enum):
    ACTIVE = "ACTIVE"
    IDLE = "IDLE"
    UNATTACHED_STORAGE = "UNATTACHED_STORAGE"
    UNMONITORED_WARNING = "UNMONITORED_WARNING"
    API_SKIPPED_WARNING = "API_SKIPPED_WARNING"
    STOPPED_EXCLUDED = "STOPPED_EXCLUDED"


@dataclass(frozen=True)
class UserAccount:
    user_id: str
    role: UserRole
    iam_permissions: Set[str] = field(default_factory=set)


@dataclass
class BillingRecord:
    resource_id: str
    provider: CloudProvider
    service: str
    project_tag: str
    monthly_cost: float


@dataclass
class ComputeInstance:
    instance_id: str
    provider: CloudProvider
    project_tag: str
    vm_state: str  # "RUNNING" | "STOPPED" | "TERMINATED"
    monthly_cost: float
    cpu_util_14d: Optional[float]  # None represents "No Data" / missing agent
    telemetry_status: TelemetryStatus = TelemetryStatus.OK


@dataclass
class StorageVolume:
    volume_id: str
    provider: CloudProvider
    project_tag: str
    size_gb: int
    unit_price_per_gb: float
    attached: bool
    unattached_days: int


@dataclass(frozen=True)
class OptimizationFinding:
    resource_id: str
    provider: CloudProvider
    project_tag: str
    status: AssetFindingStatus
    estimated_monthly_savings: float
    diagnostic_note: str


@dataclass(frozen=True)
class BudgetAlert:
    project_tag: str
    severity: str  # "WARNING_80" | "CRITICAL_100"
    current_spend: float
    budget_limit: float
    utilization_pct: float
    dispatched_at: str


@dataclass(frozen=True)
class AuditLogEntry:
    timestamp: str
    actor_id: str
    action: str
    resource_id: str
    outcome: str
    detail: str


class SchemaValidationError(ValueError):
    """Raised when an ingested cloud billing CSV fails header or row validation."""


class BillingIngestionService:
    """FR-001, FR-002 & NFR-003: Streaming CSV ingestion with atomic rollback."""

    REQUIRED_HEADERS = {"resource_id", "provider", "service", "project_tag", "monthly_cost"}

    def __init__(self) -> None:
        self._committed_records: List[BillingRecord] = []

    @property
    def records(self) -> List[BillingRecord]:
        return list(self._committed_records)

    def ingest_csv(self, csv_text: str) -> List[BillingRecord]:
        """Parse CSV text atomically; roll back completely if any row or header is invalid."""
        reader = csv.DictReader(io.StringIO(csv_text.strip()))
        if not reader.fieldnames or not self.REQUIRED_HEADERS.issubset(set(reader.fieldnames)):
            missing = sorted(self.REQUIRED_HEADERS - set(reader.fieldnames or []))
            raise SchemaValidationError(f"Missing mandatory CSV headers: {missing}")

        staged: List[BillingRecord] = []
        for row_num, row in enumerate(reader, start=2):
            try:
                provider = CloudProvider(row["provider"].strip().upper())
                cost = float(row["monthly_cost"])
                if cost < 0:
                    raise ValueError("monthly_cost cannot be negative")
                resource_id = row["resource_id"].strip()
                service = row["service"].strip()
                if not resource_id or not service:
                    raise ValueError("resource_id and service must be non-empty")
                tag = row["project_tag"].strip() or "untagged"
                staged.append(
                    BillingRecord(
                        resource_id=resource_id,
                        provider=provider,
                        service=service,
                        project_tag=tag,
                        monthly_cost=round(cost, 2),
                    )
                )
            except Exception as exc:
                # NFR-003: Atomic rollback — staged rows are discarded; _committed_records untouched
                raise SchemaValidationError(
                    f"Atomic rollback triggered at CSV line {row_num}: {exc}"
                ) from exc

        self._committed_records.extend(staged)
        return staged

    def categorize_costs(self) -> Tuple[Dict[str, float], Dict[str, float]]:
        """FR-002: Aggregate committed spend by service and by project_tag."""
        by_service: Dict[str, float] = {}
        by_project: Dict[str, float] = {}
        for rec in self._committed_records:
            by_service[rec.service] = round(by_service.get(rec.service, 0.0) + rec.monthly_cost, 2)
            by_project[rec.project_tag] = round(
                by_project.get(rec.project_tag, 0.0) + rec.monthly_cost, 2
            )
        return by_service, by_project


class AssetOptimizationEngine:
    """FR-003 & FR-004: Detects unattached storage and idle compute (<5% CPU / 14d)."""

    IDLE_CPU_THRESHOLD = 5.0
    MIN_UNATTACHED_DAYS = 7

    def evaluate_storage_volumes(self, volumes: List[StorageVolume]) -> List[OptimizationFinding]:
        findings: List[OptimizationFinding] = []
        for vol in volumes:
            if not vol.attached and vol.unattached_days >= self.MIN_UNATTACHED_DAYS:
                savings = round(vol.size_gb * vol.unit_price_per_gb, 2)
                findings.append(
                    OptimizationFinding(
                        resource_id=vol.volume_id,
                        provider=vol.provider,
                        project_tag=vol.project_tag,
                        status=AssetFindingStatus.UNATTACHED_STORAGE,
                        estimated_monthly_savings=savings,
                        diagnostic_note=(
                            f"Orphaned {vol.size_gb} GB volume unattached for {vol.unattached_days} days."
                        ),
                    )
                )
        return findings

    def evaluate_compute_instances(
        self, instances: List[ComputeInstance]
    ) -> List[OptimizationFinding]:
        """Evaluate compute instances while preventing STHKB-1, STHKB-2, and STHKB-3."""
        findings: List[OptimizationFinding] = []
        for vm in instances:
            # STHKB-2 Fix: Catch disabled monitoring APIs per project without failing batch
            if vm.telemetry_status == TelemetryStatus.API_DISABLED:
                findings.append(
                    OptimizationFinding(
                        resource_id=vm.instance_id,
                        provider=vm.provider,
                        project_tag=vm.project_tag,
                        status=AssetFindingStatus.API_SKIPPED_WARNING,
                        estimated_monthly_savings=0.0,
                        diagnostic_note=(
                            f"STHKB-2: Monitoring API disabled for project '{vm.project_tag}'; skipped safely."
                        ),
                    )
                )
                continue

            # STHKB-3 Fix: Exclude STOPPED/TERMINATED VMs from active CPU averaging
            if vm.vm_state.upper() != "RUNNING":
                findings.append(
                    OptimizationFinding(
                        resource_id=vm.instance_id,
                        provider=vm.provider,
                        project_tag=vm.project_tag,
                        status=AssetFindingStatus.STOPPED_EXCLUDED,
                        estimated_monthly_savings=0.0,
                        diagnostic_note=(
                            f"STHKB-3: VM is {vm.vm_state}; excluded from active CPU utilization averaging."
                        ),
                    )
                )
                continue

            # STHKB-1 Fix: Flag missing monitoring agent / "No Data" instead of treating as active
            if vm.telemetry_status == TelemetryStatus.MISSING_AGENT or vm.cpu_util_14d is None:
                findings.append(
                    OptimizationFinding(
                        resource_id=vm.instance_id,
                        provider=vm.provider,
                        project_tag=vm.project_tag,
                        status=AssetFindingStatus.UNMONITORED_WARNING,
                        estimated_monthly_savings=0.0,
                        diagnostic_note=(
                            "STHKB-1: Missing monitoring agent / 'No Data' telemetry; flagged for FinOps review."
                        ),
                    )
                )
                continue

            if vm.cpu_util_14d < self.IDLE_CPU_THRESHOLD:
                findings.append(
                    OptimizationFinding(
                        resource_id=vm.instance_id,
                        provider=vm.provider,
                        project_tag=vm.project_tag,
                        status=AssetFindingStatus.IDLE,
                        estimated_monthly_savings=round(vm.monthly_cost, 2),
                        diagnostic_note=(
                            f"Idle compute (<5% CPU over 14d: {vm.cpu_util_14d:.2f}%)."
                        ),
                    )
                )
            else:
                findings.append(
                    OptimizationFinding(
                        resource_id=vm.instance_id,
                        provider=vm.provider,
                        project_tag=vm.project_tag,
                        status=AssetFindingStatus.ACTIVE,
                        estimated_monthly_savings=0.0,
                        diagnostic_note=f"Active workload ({vm.cpu_util_14d:.2f}% CPU).",
                    )
                )
        return findings


class BudgetMonitorService:
    """FR-005: Project budget configuration and 80% / 100% breach alerting."""

    def __init__(self) -> None:
        self._budgets: Dict[str, float] = {}
        self._dispatched_alerts: List[BudgetAlert] = []

    def set_budget(self, project_tag: str, monthly_limit: float) -> None:
        if monthly_limit <= 0:
            raise ValueError("Budget threshold must be positive")
        self._budgets[project_tag] = round(monthly_limit, 2)

    def evaluate_spend(self, spend_by_project: Dict[str, float]) -> List[BudgetAlert]:
        alerts: List[BudgetAlert] = []
        now = datetime.now(timezone.utc).isoformat()
        for project, limit in self._budgets.items():
            spend = spend_by_project.get(project, 0.0)
            pct = (spend / limit) * 100.0
            if pct >= 100.0:
                alerts.append(BudgetAlert(project, "CRITICAL_100", spend, limit, round(pct, 2), now))
            elif pct >= 80.0:
                alerts.append(BudgetAlert(project, "WARNING_80", spend, limit, round(pct, 2), now))
        self._dispatched_alerts.extend(alerts)
        return alerts


class RemediationAuditService:
    """FR-007 & NFR-004: Pre-flight RBAC/IAM guard (STHKB-4) and immutable audit trail."""

    REQUIRED_TERMINATION_PERM = "cloud.assets.terminate"

    def __init__(self) -> None:
        self.audit_logs: List[AuditLogEntry] = []

    def _require_remediation_permission(self, user: UserAccount, resource_id: str) -> None:
        if user.role != UserRole.CLOUD_ADMIN or self.REQUIRED_TERMINATION_PERM not in user.iam_permissions:
            self.audit_logs.append(
                AuditLogEntry(
                    timestamp=datetime.now(timezone.utc).isoformat(),
                    actor_id=user.user_id,
                    action="TERMINATE_DENIED",
                    resource_id=resource_id,
                    outcome="403_FORBIDDEN",
                    detail="STHKB-4 Guard: Insufficient role or IAM termination permission.",
                )
            )
            raise PermissionError(
                f"403 Forbidden: User '{user.user_id}' lacks Cloud Admin IAM permission '{self.REQUIRED_TERMINATION_PERM}'."
            )

    def remediate_asset(self, user: UserAccount, resource_id: str, action: str, reason: str) -> AuditLogEntry:
        normalized_action = action.strip().upper()
        if normalized_action not in {"DECOMMISSION", "SCHEDULE_SHUTDOWN", "IGNORE"}:
            raise ValueError(f"Unsupported remediation action: {action}")

        if normalized_action == "DECOMMISSION":
            self._require_remediation_permission(user, resource_id)

        entry = AuditLogEntry(
            timestamp=datetime.now(timezone.utc).isoformat(),
            actor_id=user.user_id,
            action=normalized_action,
            resource_id=resource_id,
            outcome="APPLIED",
            detail=reason,
        )
        self.audit_logs.append(entry)
        return entry


def run_verification_suite() -> None:
    print("=" * 72)
    print("Running Multi-Cloud Asset Cost Optimization Portal Verification Suite")
    print("=" * 72)

    # [TEST 1] FR-001, FR-002 & NFR-003: CSV Ingestion, Tag Categorization & Atomic Rollback
    print("\n[TEST 1] FR-001/FR-002/NFR-003: CSV Ingestion & Atomic Rollback...")
    ingestion = BillingIngestionService()
    valid_csv = (
        "resource_id,provider,service,project_tag,monthly_cost\n"
        "i-aws-01,AWS,Compute,finops-core,120.00\n"
        "vol-az-02,AZURE,Storage,,45.50\n"
        "vm-gcp-03,GCP,Compute,ml-pipeline,850.00\n"
    )
    rows = ingestion.ingest_csv(valid_csv)
    assert len(rows) == 3
    by_service, by_project = ingestion.categorize_costs()
    assert by_service["Compute"] == 970.00 and by_project["untagged"] == 45.50

    bad_csv = (
        "resource_id,provider,service,project_tag,monthly_cost\n"
        "i-aws-99,AWS,Compute,test,50.00\n"
        "i-bad,AWS,Compute,test,-10.00\n"
    )
    try:
        ingestion.ingest_csv(bad_csv)
        raise AssertionError("Expected SchemaValidationError on negative cost")
    except SchemaValidationError:
        assert len(ingestion.records) == 3  # Atomic rollback preserved prior 3 records
    print("  -> PASSED: CSV parsed, untagged routed, corrupt upload rolled back atomically.")

    # [TEST 2] FR-003: Unattached Storage Detection
    print("\n[TEST 2] FR-003: Unattached Storage Volume Detection...")
    optimizer = AssetOptimizationEngine()
    volumes = [
        StorageVolume("ebs-orphan-1", CloudProvider.AWS, "finops-core", 500, 0.10, attached=False, unattached_days=14),
        StorageVolume("ebs-recent-2", CloudProvider.AWS, "finops-core", 200, 0.10, attached=False, unattached_days=3),
        StorageVolume("ebs-inuse-3", CloudProvider.AZURE, "ml-pipeline", 1000, 0.12, attached=True, unattached_days=0),
    ]
    vol_findings = optimizer.evaluate_storage_volumes(volumes)
    assert len(vol_findings) == 1
    assert vol_findings[0].resource_id == "ebs-orphan-1"
    assert vol_findings[0].estimated_monthly_savings == 50.00
    print("  -> PASSED: Orphaned >= 7d volume flagged with $50.00/mo savings; attached & <7d excluded.")

    # [TEST 3] FR-004 & Defect Fixes STHKB-1, STHKB-2, STHKB-3
    print("\n[TEST 3] FR-004 & Defects STHKB-1..3: Idle Compute & Telemetry Edge Cases...")
    vms = [
        ComputeInstance("vm-idle", CloudProvider.AWS, "finops-core", "RUNNING", 180.0, 2.4, TelemetryStatus.OK),
        ComputeInstance("vm-active", CloudProvider.AWS, "finops-core", "RUNNING", 220.0, 42.0, TelemetryStatus.OK),
        ComputeInstance("vm-noagent", CloudProvider.GCP, "analytics", "RUNNING", 140.0, None, TelemetryStatus.MISSING_AGENT),
        ComputeInstance("vm-apidisabled", CloudProvider.GCP, "legacy-proj", "RUNNING", 90.0, None, TelemetryStatus.API_DISABLED),
        ComputeInstance("vm-stopped", CloudProvider.AZURE, "dev-sandbox", "STOPPED", 0.0, 0.0, TelemetryStatus.OK),
    ]
    vm_findings = {f.resource_id: f for f in optimizer.evaluate_compute_instances(vms)}
    assert vm_findings["vm-idle"].status == AssetFindingStatus.IDLE
    assert vm_findings["vm-active"].status == AssetFindingStatus.ACTIVE
    assert vm_findings["vm-noagent"].status == AssetFindingStatus.UNMONITORED_WARNING
    assert vm_findings["vm-apidisabled"].status == AssetFindingStatus.API_SKIPPED_WARNING
    assert vm_findings["vm-stopped"].status == AssetFindingStatus.STOPPED_EXCLUDED
    print("  -> PASSED: Idle (<5% CPU) flagged; STHKB-1, STHKB-2, and STHKB-3 handled cleanly.")

    # [TEST 4] FR-005: Budget Breach Alerts (80% Warning / 100% Critical)
    print("\n[TEST 4] FR-005: Budget Monitoring & Breach Alerting...")
    budget_svc = BudgetMonitorService()
    budget_svc.set_budget("finops-core", 140.00)  # spend = 120.00 => 85.7% (WARNING_80)
    budget_svc.set_budget("ml-pipeline", 800.00)  # spend = 850.00 => 106.25% (CRITICAL_100)
    budget_svc.set_budget("untagged", 500.00)     # spend = 45.50  => 9.1% (No Alert)
    alerts = {a.project_tag: a for a in budget_svc.evaluate_spend(by_project)}
    assert alerts["finops-core"].severity == "WARNING_80"
    assert alerts["ml-pipeline"].severity == "CRITICAL_100"
    assert "untagged" not in alerts
    print("  -> PASSED: 80% Warning & 100% Critical breach alerts dispatched accurately.")

    # [TEST 5] FR-007, NFR-002, NFR-004 & Defect Fix STHKB-4
    print("\n[TEST 5] FR-007 & STHKB-4: Pre-flight IAM Guard & Audit Log...")
    remediation = RemediationAuditService()
    analyst = UserAccount("sujal-analyst", UserRole.FINOPS_ANALYST, set())
    admin = UserAccount("cloud-admin-1", UserRole.CLOUD_ADMIN, {RemediationAuditService.REQUIRED_TERMINATION_PERM})
    try:
        remediation.remediate_asset(analyst, "vm-idle", "DECOMMISSION", "Cost cleanup")
        raise AssertionError("Expected PermissionError for analyst termination")
    except PermissionError:
        pass
    entry = remediation.remediate_asset(admin, "vm-idle", "DECOMMISSION", "Approved idle VM cleanup")
    assert entry.outcome == "APPLIED"
    assert len(remediation.audit_logs) == 2
    assert remediation.audit_logs[0].outcome == "403_FORBIDDEN"
    print("  -> PASSED: Unauthorized termination blocked with 403 (STHKB-4 FIXED); audit log recorded.")

    print("\n" + "=" * 72)
    print("ALL 5 VERIFICATION CHECKS PASSED SUCCESSFULLY (100% GREEN)")
    print("=" * 72)


if __name__ == "__main__":
    run_verification_suite()
