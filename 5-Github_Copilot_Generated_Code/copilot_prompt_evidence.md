# GitHub Copilot Code Generation & Engineering Evidence

**Problem Statement #45:** Multi-Cloud Asset Cost Optimization Portal  
**Student:** Sujal T H | **SRN:** PES1UG24CS476  
**Course:** Software Engineering Lab (UE24CS252AA) — Individual Project Assignment  
**Implementation File:** [`finops_cost_optimizer.py`](./finops_cost_optimizer.py)  

---

## 1. Executive Summary

This deliverable documents the prompt engineering workflow, Python 3 domain implementation, and Jira defect remediation achieved using **GitHub Copilot**. The module [`finops_cost_optimizer.py`](./finops_cost_optimizer.py) implements the core FinOps backend services for **Problem Statement #45** and directly resolves all four Jira defects (`STHKB-1` through `STHKB-4`) tracked in `Sujal_t_h_kanban_bug` (`SElab2`).

---

## 2. GitHub Copilot Prompt Engineering Journal

### Prompt 1: Multi-Cloud Domain Entities & Enums
> *"Create Python dataclasses and enums for a Multi-Cloud Asset Cost Optimization Portal (AWS, Azure, GCP). Include `CloudProvider`, `UserRole` (`FINOPS_ANALYST`, `CLOUD_ADMIN`), `TelemetryStatus`, `BillingRecord`, `ComputeInstance`, `StorageVolume`, `BudgetAlert`, and `AuditLogEntry`."*

**Generated Output:** Clean typed dataclasses and string enums modeling multi-cloud assets, utilization telemetry states, and immutable audit entries.

---

### Prompt 2: `FR-001`, `FR-002` & `NFR-003` — Streaming CSV Ingestion with Atomic Rollback
> *"Implement `BillingIngestionService` to parse AWS/Azure/GCP billing CSVs, validate required columns (`resource_id`, `provider`, `service`, `project_tag`, `monthly_cost`), route empty project tags to `untagged`, and perform atomic rollback (`SchemaValidationError`) if any row is malformed or negative without altering prior committed records."*

**Generated Output:** Implemented `ingest_csv()` with staged batch validation so any malformed row aborts cleanly before committing, plus `categorize_costs()` aggregating by service and `project_tag`.

---

### Prompt 3: `FR-003` & `FR-004` — Unattached Storage & Idle Compute + Fixes for `STHKB-1`, `STHKB-2`, `STHKB-3`
> *"Implement `AssetOptimizationEngine` to flag unattached storage volumes (`>= 7` days) with monthly savings (`size_gb * unit_price_per_gb`) and compute instances with `< 5%` average CPU over 14 days. Fix Jira defects: `STHKB-1` (emit `UNMONITORED_WARNING` when monitoring agent is missing / `'No Data'`), `STHKB-2` (handle `API_DISABLED` per project without crashing the batch), and `STHKB-3` (exclude `STOPPED` VMs from active CPU averaging)."*

**Generated Output:** Explicit telemetry-state and lifecycle-state guards inside `evaluate_compute_instances()`, preventing silent misclassification and batch crashes.

---

### Prompt 4: `FR-005` & `FR-007` — Budget Breach Alerts & IAM Guard (`STHKB-4` Fix)
> *"Implement `BudgetMonitorService` triggering `WARNING_80` at `>= 80%` and `CRITICAL_100` at `>= 100%` project spend, and `RemediationAuditService` fixing `STHKB-4` by enforcing `CLOUD_ADMIN` role and `cloud.assets.terminate` IAM permission before decommission, raising `PermissionError` (`403 Forbidden`) and logging every decision."*

**Generated Output:** Pre-flight `_require_remediation_permission()` guard with immutable `audit_logs` recording both `403_FORBIDDEN` denials and `APPLIED` actions.

---

## 3. Execution & Verification Output

Run the built-in verification suite:
```bash
python 5-Github_Copilot_Generated_Code/finops_cost_optimizer.py
```

```text
========================================================================
Running Multi-Cloud Asset Cost Optimization Portal Verification Suite
========================================================================

[TEST 1] FR-001/FR-002/NFR-003: CSV Ingestion & Atomic Rollback...
  -> PASSED: CSV parsed, untagged routed, corrupt upload rolled back atomically.

[TEST 2] FR-003: Unattached Storage Volume Detection...
  -> PASSED: Orphaned >= 7d volume flagged with $50.00/mo savings; attached & <7d excluded.

[TEST 3] FR-004 & Defects STHKB-1..3: Idle Compute & Telemetry Edge Cases...
  -> PASSED: Idle (<5% CPU) flagged; STHKB-1, STHKB-2, and STHKB-3 handled cleanly.

[TEST 4] FR-005: Budget Monitoring & Breach Alerting...
  -> PASSED: 80% Warning & 100% Critical breach alerts dispatched accurately.

[TEST 5] FR-007 & STHKB-4: Pre-flight IAM Guard & Audit Log...
  -> PASSED: Unauthorized termination blocked with 403 (STHKB-4 FIXED); audit log recorded.

========================================================================
ALL 5 VERIFICATION CHECKS PASSED SUCCESSFULLY (100% GREEN)
========================================================================
```
