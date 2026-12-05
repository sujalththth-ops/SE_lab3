# Requirements Engineering: Functional & Non-Functional Requirements

**Course:** Software Engineering Lab (UE24CS252AA) — Individual Project Assignment  
**Problem Statement #45:** Multi-Cloud Asset Cost Optimization Portal  
**Domain:** Developer Tools & IT Operations  
**Student:** Sujal T H | **SRN:** PES1UG24CS476  
**Institution:** PES University, Department of Computer Science & Engineering  

---

## 1. Executive Summary & Domain Scope

The **Multi-Cloud Asset Cost Optimization Portal** is a FinOps analytics and governance platform engineered to give cloud finance and operations teams unified visibility and cost-reduction control across **AWS, Microsoft Azure, and Google Cloud Platform (GCP)**. It ingests multi-gigabyte billing CSV exports, normalizes and categorizes costs by cloud service and project tag, detects unattached storage volumes and idle compute instances (`< 5%` average CPU utilization over 14 consecutive days), dispatches automated budget breach alerts (`80%` warning / `100%` critical), and records accountable remediation actions.

This document formalizes the complete set of **Functional Requirements (FR)** and **Non-Functional Requirements (NFR)** traced from **Lab 1** (Problem Statement #45 & UML Use Cases), **Lab 2** (Jira Kanban `Sujal_t_h_kanban`, Scrum `Sujal_t_h_Scrum`, and Bug Tracking `Sujal_t_h_kanban_bug` defects `STHKB-1` to `STHKB-4`), and **Lab 3** architecture and verification.

---

## 2. Functional Requirements (FR)

| Req ID | Requirement Name | Priority | Primary Actor | Description & Processing Rules | Acceptance Criteria |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **FR-001** | Multi-Cloud Billing CSV Ingestion & Schema Validation | **High** | FinOps Analyst | The system shall ingest AWS CUR, Azure Cost Export, and GCP Billing CSV files (up to 5 GB per batch), validate mandatory schema headers (`resource_id`, `provider`, `service`, `project_tag`, `usage_cost`, `cpu_util_14d`), and reject malformed files atomically without corrupting existing records. | **Pass:** 100% of valid CSV rows are parsed with atomic commit; malformed headers trigger immediate rollback and downloadable row-level error CSV.<br>**Fail:** Valid rows silently dropped or partial corrupt rows persisted. |
| **FR-002** | Cloud Cost Categorization by Service & Project Tag | **High** | FinOps Analyst | The system shall normalize currencies and categorize every ingested billing line item by cloud provider (`AWS`, `Azure`, `GCP`), cloud service (`Compute`, `Storage`, `Networking`, `Database`), and `project_tag`, assigning fallback `untagged` classification when tags are missing. | **Pass:** 100% of ingested cost records aggregate accurately by service and project tag, matching raw CSV sum within `+/- 0.01%`.<br>**Fail:** Untagged rows omitted from totals or service totals diverge from input CSV. |
| **FR-003** | Unattached Storage Volume Detection & Savings Estimation | **High** | FinOps Analyst / Cloud Admin | The system shall identify unattached cloud storage volumes (AWS EBS, Azure Managed Disks, GCP Persistent Disks) remaining orphaned for `>= 7` days across ingested inventories and compute projected monthly savings per volume. | **Pass:** 100% of unattached volumes (`>= 7` days) appear in the optimization queue with monthly savings accurate within `+/- 1%` of regional unit pricing.<br>**Fail:** Attached/in-use volumes flagged as unattached or savings estimate inaccurate. |
| **FR-004** | Idle Compute Instance Detection (`< 5%` CPU over 14 Days) | **High** | FinOps Analyst / Cloud Admin | The system shall evaluate 14-day trailing CPU utilization for running compute instances and flag instances with `< 5%` average CPU utilization as Idle with estimated monthly savings. Missing monitoring agents (`"No Data"`/`N/A`), disabled project APIs, and `STOPPED` VMs must be handled explicitly without silent misclassification. | **Pass:** Running VMs with `< 5%` CPU over 14d are flagged `IDLE`; missing telemetry triggers `UNMONITORED_WARNING` (`STHKB-1`), disabled APIs skip gracefully (`STHKB-2`), and stopped VMs are excluded from active CPU averages (`STHKB-3`).<br>**Fail:** Active VM (`>= 5%` CPU) flagged idle or unmonitored VM silently treated as active. |
| **FR-005** | Budget Threshold Configuration & Breach Alert Dispatch | **High** | FinOps Analyst | The system shall allow the FinOps Analyst to configure monthly project budget thresholds and automatically dispatch alerts via Email, Slack, or Webhook when actual or forecasted spend reaches `80%` (Warning) or `100%` (Critical). | **Pass:** Breach notification containing project tag, current spend, and budget limit is dispatched within `60 s` of detection; duplicate alerts suppressed within cooldown.<br>**Fail:** Breach missed, delayed `> 60 s`, or falsely triggered below `80%`. |
| **FR-006** | Interactive Multi-Cloud Cost Optimization Dashboard | **Medium** | FinOps Analyst / Cloud Admin | The system shall provide an interactive dashboard allowing filtering of spend, idle compute, and unattached storage recommendations by cloud provider, service, project tag, and date range, with optional CSV/PDF savings report export. | **Pass:** Filter updates recalculate KPIs, charts, and tables within `<= 2.0 s`; exported CSV/PDF matches filtered dashboard totals.<br>**Fail:** Filtered totals diverge from raw categorized records or exceed latency bound. |
| **FR-007** | Asset Remediation Workflow & IAM Permission Audit | **Medium** | Cloud Administrator | The system shall enable authorized Cloud Administrators to record remediation actions (`Decommission`, `Schedule Shutdown`, `Ignore`) on flagged assets, verify IAM termination permissions before execution, and write an immutable audit log entry. | **Pass:** Insufficient IAM permissions or non-admin roles are rejected with `403 Forbidden` before cloud action (`STHKB-4`); authorized actions persist with `user_id`, `timestamp`, and `reason`.<br>**Fail:** Unauthorized termination attempted or audit entry omitted. |

---

## 3. Non-Functional Requirements (NFR)

| Req ID | Quality Attribute | Target Standard & Metric | Acceptance Criteria | Rationale & Architectural Mechanism |
| :--- | :--- | :--- | :--- | :--- |
| **NFR-001** | Performance & Scalability | - Parse multi-gigabyte billing CSVs (up to `5 GB` per batch) and update cost dashboards in `< 2 minutes` (`< 120 s`).<br>- Interactive dashboard filter queries respond in `<= 2.0 s` under `50` concurrent FinOps users. | **Pass:** Benchmark test with `5 GB` CSV completes ingestion + cache refresh in `< 120 s` without OOM; dashboard filter P95 latency `<= 2.0 s`.<br>**Fail:** Ingestion exceeds `120 s` or memory exhaustion occurs. | Streaming chunked CSV workers and Redis pre-aggregated KPI caches ensure rapid analytics across massive enterprise billing exports. |
| **NFR-002** | Security & Data Confidentiality | - All billing uploads, API calls, and alert webhooks encrypted in transit via **TLS 1.3**.<br>- Stored financial and asset records encrypted at rest via **AES-256**.<br>- Strict **RBAC** separating `FinOps Analyst` and `Cloud Administrator` privileges. | **Pass:** Security scan confirms TLS 1.3 cipher enforcement and AES-256 storage; RBAC tests reject unauthorized termination actions with `403 Forbidden` (`STHKB-4`).<br>**Fail:** Unencrypted transport/storage or privilege escalation detected. | Cloud billing CSVs expose sensitive organizational infrastructure topology, spend, and account identifiers requiring defense-in-depth protection. |
| **NFR-003** | Reliability & Atomic Data Integrity | - `>= 99.9%` monthly service uptime for dashboard and budget alerting (`<= 43.8 mins` downtime/month).<br>- Atomic transaction rollback on malformed/interrupted CSV uploads. | **Pass:** Fault-injection tests with truncated/malformed CSVs trigger 100% rollback with zero corruption of prior cost data; health probes confirm `>= 99.9%` uptime.<br>**Fail:** Partial corrupt records committed or service crashes on malformed input. | Guarantees trustworthy financial reporting and uninterrupted budget breach monitoring across monthly billing cycles. |
| **NFR-004** | Auditability & Observability | - Immutable structured JSON audit logs for all ingestion batches, remediation actions (`Decommission`/`Ignore`), permission denials, and budget breach alerts. | **Pass:** Every remediation, ingestion, and alert event appends an immutable record containing `timestamp`, `actor_id`, `role`, `resource_id`, and `outcome`.<br>**Fail:** Unaudited asset termination or missing ingestion failure trace. | Supports FinOps compliance reviews, root-cause diagnosis of telemetry gaps (`STHKB-1`..`STHKB-3`), and governance accountability. |

---

## 4. Traceability Summary (Lab 1 → Lab 2 → Lab 3)

1. **Lab 1 Artifacts (`Lab1_activity_Sujal_PES1UG24CS476`):** Requirements Table (`FR-001`–`FR-005`, `NFR-001`–`NFR-002`), UML Use-Case Diagram (`UC-01`–`UC-08` with `«include»`/`«extend»`), and 1-page Use-Case Flow Specification (`UC-01`).
2. **Lab 2 Jira Workspaces (`SElab2`):** Kanban (`Sujal_t_h_kanban`, Epics `STHK-8`–`STHK-11`, Items `STHK-1`–`STHK-7`), Scrum (`Sujal_t_h_Scrum`, 29 Story Points, `STHS Sprint 1`), and Bug Tracker (`Sujal_t_h_kanban_bug`, Defects `STHKB-1`–`STHKB-4`).
3. **Lab 3 Deliverables (`SElab3`):** Bidirectional RTM (`RTM_Table.md`), 4-Tier Layered Architecture (`2-Architectural_Diagram`), IEEE 830 SRS & WBS (`4-SRS_and_Work_Breakdown_Steps`), Copilot Core Engine (`5-Github_Copilot_Generated_Code`), and Software Testing Suite (`6-Software_Testing_Tools`).
