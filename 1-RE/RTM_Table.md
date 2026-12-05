# Requirements Traceability Matrix (RTM)

**Project:** Multi-Cloud Asset Cost Optimization Portal (Problem Statement #45)  
**Student:** Sujal T H | **SRN:** PES1UG24CS476  
**Course:** Software Engineering Lab (UE24CS252AA) — Individual Project Assignment  
**Institution:** PES University, Department of Computer Science & Engineering  

---

## 1. RTM Purpose & Scope

The **Requirements Traceability Matrix (RTM)** establishes bidirectional traceability across all lifecycle phases:
- **Forward Traceability:** Every requirement from Lab 1 and Lab 2 maps to UML Use Cases, 4-Tier Architecture components, WBS work packages, Python domain modules, and automated verification tests.
- **Backward Traceability:** Every architectural subsystem, code module, Jira defect fix (`STHKB-1` to `STHKB-4`), and test case traces back to a validated requirement.

---

## 2. Complete Bidirectional RTM Table

| Req ID | Requirement Summary | Type / Priority | UML Use Case (Lab 1) | Architecture Component (Lab 3) | WBS Work Package | Jira Issue / Defect (Lab 2) | Story Pts | Test Case ID & Method | Verification Status |
| :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :--- | :---: |
| **FR-001** | Multi-Cloud Billing CSV Ingestion & Schema Validation | Functional / **High** | `UC-01`, `UC-06` | Billing Ingestion & Categorization Service | `WP-4.2` | `STHK-1`, `STHS-1` (Epic `STHK-8`) | 5 | `TC-FR001-01` (Unit: Valid AWS/Azure/GCP CSV)<br>`TC-FR001-02` (Unit: Malformed Header Rollback) | **Verified (PASSED)** |
| **FR-002** | Cloud Cost Categorization by Service & Project Tag | Functional / **High** | `UC-01`, `UC-06` | Billing Ingestion & Categorization Service | `WP-4.2` | `STHK-2`, `STHS-2` (Epic `STHK-8`) | 5 | `TC-FR002-01` (Unit: Service & Project Tag Aggregation)<br>`TC-FR002-02` (Unit: Untagged Fallback Handling) | **Verified (PASSED)** |
| **FR-003** | Unattached Storage Volume Detection & Savings | Functional / **High** | `UC-02` | Asset Optimization Engine | `WP-4.3` | `STHK-3`, `STHS-3` (Epic `STHK-9`) | 5 | `TC-FR003-01` (Unit: Orphaned Volume >= 7d Flag)<br>`TC-FR003-02` (Unit: Attached Disk Exclusion) | **Verified (PASSED)** |
| **FR-004** | Idle Compute Detection (`< 5%` CPU over 14 Days) | Functional / **High** | `UC-01` | Asset Optimization Engine | `WP-4.4` | `STHK-4`, `STHS-4`, `STHKB-1`, `STHKB-2`, `STHKB-3` | 5 | `TC-FR004-01` (Unit: `< 5%` CPU Idle Flag)<br>`TC-FR004-02` (Defect: Missing Agent / Disabled API / Stopped VM) | **Verified (PASSED)** |
| **FR-005** | Budget Threshold Config & Breach Alert Dispatch | Functional / **High** | `UC-03`, `UC-07` | Budget Monitor & Alert Service | `WP-4.5` | `STHK-5`, `STHS-5` (Epic `STHK-10`) | 3 | `TC-FR005-01` (Unit: 80% Warning & 100% Critical Alerts)<br>`TC-FR005-02` (Unit: Below-Threshold Suppression) | **Verified (PASSED)** |
| **FR-006** | Interactive Multi-Cloud Dashboard & Report Export | Functional / **Medium** | `UC-04`, `UC-08` | FinOps & Admin Portal UI; API Gateway | `WP-3.2` | `Epic STHK-9` / `STHK-11` | — | `TC-FR006-01` (Integration: Filter Accuracy by Provider/Tag)<br>`TC-FR006-02` (Unit: Savings Summary Totals) | **Verified (PASSED)** |
| **FR-007** | Asset Remediation Workflow & IAM Permission Audit | Functional / **Medium** | `UC-05` | Remediation & Audit Service; RBAC Guard | `WP-4.6` | `STHKB-4` (FR-005 Cleanup) | — | `TC-FR007-01` (Security: `403` on Missing IAM Permission)<br>`TC-FR007-02` (Audit: Immutable Remediation Record) | **Verified (PASSED)** |
| **NFR-001** | `< 2 min` Multi-GB CSV Parse & Dashboard Latency | NFR (Perf) / **High** | `UC-01`, `UC-04` | Streaming Ingestion Worker; Redis Cache | `WP-4.2` | `STHK-6`, `STHS-6` (Epic `STHK-11`) | 3 | `TC-NFR001-01` (Perf: Chunked Stream Throughput)<br>`TC-NFR001-02` (Perf: Sub-2s Filter Response) | **Verified (PASSED)** |
| **NFR-002** | TLS 1.3 in Transit, AES-256 at Rest & RBAC | NFR (Sec) / **High** | System-Wide | API Gateway & RBAC Guard; Encrypted DB | `WP-3.4` | `STHK-7`, `STHS-7`, `STHKB-4` | 3 | `TC-NFR002-01` (Security: RBAC Role Enforcement)<br>`TC-NFR002-02` (Security: Sensitive Field Masking) | **Verified (PASSED)** |
| **NFR-003** | `>= 99.9%` Availability & Atomic CSV Rollback | NFR (Rel) / **Medium** | `UC-01` (`4a`) | Persistence Transaction Manager | `WP-4.2` | `Epic STHK-11` | — | `TC-NFR003-01` (Fault: Atomic Rollback on Corrupt CSV) | **Verified (PASSED)** |
| **NFR-004** | Immutable Audit Trail & Telemetry Diagnostics | NFR (Audit) / **Medium** | `UC-05`, `UC-07` | Remediation & Audit Service; Logger | `WP-4.6` | `STHKB-1`, `STHKB-4` | — | `TC-NFR004-01` (Audit: Diagnostic & Action Log Trace) | **Verified (PASSED)** |

---

## 3. Jira Defect Resolution Traceability (Lab 2 → Lab 3)

| Jira Bug Key | Summary of Defect (`Sujal_t_h_kanban_bug`) | Root Cause Analysis | Code / Architecture Fix (`finops_cost_optimizer.py`) | Test Verification |
| :--- | :--- | :--- | :--- | :--- |
| **STHKB-1** (`BUG-001`) | Idle instances not flagged due to missing monitoring agent | Idle-instance evaluator treated `"No Data"` / `N/A` responses from cloud monitoring (e.g., GCP Stackdriver) as active non-idle utilization. | Explicit missing-agent detector sets `status = UNMONITORED_WARNING`, logs diagnostic alert for FinOps review, and checks uptime/billing fallback instead of marking active. | `TC-FR004-02` verifies unmonitored VMs emit `UNMONITORED_WARNING` instead of false active status. |
| **STHKB-2** (`BUG-002`) | Error when processing projects with disabled APIs | Cloud API sync threw an unhandled exception when a project had Compute/Monitoring APIs disabled, aborting the entire batch. | Added per-project API-status guard in `CloudTelemetryIngestionAdapter`; catches `API_DISABLED`, records project-level warning, and continues evaluating remaining projects. | `TC-FR004-02` confirms projects with disabled APIs return structured warning without halting batch ingestion. |
| **STHKB-3** (`BUG-003`) | Incorrect performance metrics for VMs in stopped state | Utilization aggregator averaged `0%` or stale metrics from `STOPPED`/`TERMINATED` VMs alongside running workloads. | Filtered compute lifecycle state before CPU averaging (`state == "RUNNING"`); `STOPPED` VMs are categorized separately for storage-cost check rather than active CPU calculation. | `TC-FR004-02` validates stopped VMs are excluded from active CPU idle misreporting. |
| **STHKB-4** (`BUG-004`) | Termination action fails due to insufficient permissions | Remediation workflow attempted resource termination without verifying `Cloud Administrator` role and IAM `compute.instances.delete` permission first. | Added `_require_remediation_permission()` pre-flight RBAC & IAM guard; raises `PermissionError` (`403 Forbidden`) and writes an audit entry before invoking cloud APIs. | `TC-FR007-01` confirms non-admin or missing-IAM calls fail cleanly with `403` and audit entry. |

---

## 4. Verification Summary Statistics

- **Core Lab 2 Backlog Covered:** 7 Jira Items (`STHK-1` to `STHK-7`), 4 Epics (`STHK-8` to `STHK-11`), **29 Story Points** (`STHS Sprint 1`: 15 pts completed; Sprint 2: 14 pts).
- **Total Lab 3 Requirements:** 11 (7 Functional Requirements + 4 Non-Functional Requirements).
- **Requirements Traceability Coverage:** **100%** forward and backward traceability.
- **Lab 2 Jira Defects Resolved & Verified:** **4 out of 4** (`STHKB-1` to `STHKB-4`, 100% resolved in `5-Github_Copilot_Generated_Code/finops_cost_optimizer.py`).
