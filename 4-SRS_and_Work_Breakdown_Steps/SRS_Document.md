# Software Requirements Specification (SRS)

**Standard:** IEEE Std 830-1998 Format  
**Project:** Multi-Cloud Asset Cost Optimization Portal  
**Problem Statement #45** | **Domain:** Developer Tools & IT Operations  
**Student:** Sujal T H | **SRN:** PES1UG24CS476  
**Institution:** PES University, Department of Computer Science & Engineering  

---

## 1. Introduction

### 1.1 Purpose
This Software Requirements Specification (SRS) defines the complete functional and non-functional requirements for the **Multi-Cloud Asset Cost Optimization Portal**. It establishes the technical baseline across requirements engineering, architecture, Jira Agile planning, Python core implementation, and software testing.

### 1.2 Scope of the Software Product
The portal is a FinOps analytics and cloud governance web platform that:
- Ingests multi-gigabyte **AWS CUR, Azure Cost Export, and GCP Billing CSV** files (`FR-001`).
- Normalizes currencies and categorizes costs by cloud service and `project_tag` (`FR-002`).
- Detects **unattached storage volumes** (`>= 7` days orphaned) and calculates monthly savings (`FR-003`).
- Identifies **idle compute instances** (`< 5%` average CPU utilization over 14 consecutive days) while explicitly surfacing missing monitoring agents (`STHKB-1`), disabled project APIs (`STHKB-2`), and stopped VMs (`STHKB-3`) (`FR-004`).
- Monitors monthly project budgets and dispatches automated **breach alerts** (`80%` Warning, `100%` Critical) (`FR-005`).
- Provides an interactive multi-cloud cost dashboard with CSV/PDF export (`FR-006`) and Cloud Admin asset remediation with pre-flight IAM validation (`FR-007`, resolving `STHKB-4`).

### 1.3 Definitions, Acronyms, and Abbreviations
- **SRS:** Software Requirements Specification
- **RTM:** Requirements Traceability Matrix
- **FinOps:** Cloud Financial Operations
- **RBAC / IAM:** Role-Based Access Control / Identity and Access Management
- **CUR:** AWS Cost and Usage Report
- **STHK / STHS / STHKB:** Sujal T H Jira Kanban, Scrum, and Bug Tracking Keys (`SElab2`)

### 1.4 References
- IEEE Std 830-1998: *Recommended Practice for Software Requirements Specifications*.
- PES University CSE Lab 1 Problem Statement #45 (`Lab1_activity_Sujal_PES1UG24CS476`).
- Lab 2 Jira Reports (`Sujal_T_H_Kanban`, `Sujal_T_H_Scrum`, `Sujal_T_H_BugTracking` in `SElab2`).

---

## 2. Overall Description

### 2.1 Product Perspective
The portal follows a **4-Tier Layered Architecture** (Presentation, API Gateway & RBAC Guard, Core FinOps Domain Services, and Persistence & Cloud Adapters) with event-driven budget breach alerting.

### 2.2 User Classes and Characteristics
- **FinOps Analyst:** Uploads billing CSVs, inspects cost categorization by service/tag, configures project budget thresholds, and exports savings reports.
- **Cloud Administrator:** Reviews flagged idle compute instances and unattached storage volumes, performs remediation (`Decommission`, `Schedule Shutdown`, `Ignore`), and verifies IAM permissions.
- **Cloud Billing Providers (External System):** AWS, Azure, and GCP billing exports and monitoring telemetry APIs (CloudWatch, Azure Monitor, GCP Stackdriver).
- **Alert Notification Service (External System):** Email (SMTP), Slack, and Webhook targets receiving budget breach payloads.

### 2.3 Operating Environment
- **Backend Runtime:** Python 3.12+ microservices / domain engine.
- **Database & Cache:** PostgreSQL 16 (AES-256 encrypted at rest) + Redis 7 KPI cache.
- **Transport Security:** HTTPS / TLS 1.3 across all portal and webhook endpoints.
- **Client Browsers:** Modern desktop browsers (Chrome, Edge, Firefox, Safari).

### 2.4 Design and Implementation Constraints
- Must stream and parse multi-gigabyte CSV batches (up to `5 GB`) and refresh dashboards in `< 120 s` (`NFR-001`).
- Malformed or partial CSV uploads must execute atomic rollback with zero corruption of existing cost data (`NFR-003`).
- Resource termination requires both `Cloud Administrator` RBAC role and verified IAM delete permissions (`STHKB-4`).

---

## 3. Specific Requirements

### 3.1 External Interface Requirements
- **User Interfaces:** Multi-cloud FinOps dashboard with provider/service/tag/date filters (`<= 2.0 s` response), CSV upload wizard with validation error download, and Cloud Admin remediation queue.
- **Software Interfaces:** RESTful JSON API (`POST /api/v1/billing/ingest`, `GET /api/v1/assets/idle`, `POST /api/v1/budgets`, `POST /api/v1/assets/{id}/remediate`).
- **Communications Interfaces:** TLS 1.3 for all inbound/outbound REST and alert webhook connections.

### 3.2 System Features & Functional Requirements
- **Feature 1 (`FR-001` — Billing CSV Ingestion & Validation):** Streams AWS/Azure/GCP CSVs (`<= 5 GB`), verifies mandatory headers, and rolls back atomically on schema errors.
- **Feature 2 (`FR-002` — Service & Project Tag Cost Categorization):** Aggregates spend by provider, service, and `project_tag` (routing untagged items to `untagged`).
- **Feature 3 (`FR-003` — Unattached Storage Volume Detection):** Flags unattached disks (`>= 7` days) and computes monthly cost savings from regional unit pricing.
- **Feature 4 (`FR-004` — Idle Compute Detection `< 5%` CPU / 14d):** Identifies underutilized running VMs (`< 5%` CPU over 14d), emits `UNMONITORED_WARNING` on missing agents (`STHKB-1`), handles disabled project APIs cleanly (`STHKB-2`), and excludes `STOPPED` VMs from active CPU averages (`STHKB-3`).
- **Feature 5 (`FR-005` — Budget Thresholds & Breach Alerts):** Triggers 80% Warning and 100% Critical alerts via Email/Slack/Webhook within `60 s`.
- **Feature 6 (`FR-006` — Interactive Dashboard & Report Export):** Filters KPIs and asset queues in `<= 2.0 s` and exports matching CSV/PDF reports.
- **Feature 7 (`FR-007` — Remediation & IAM Permission Guard):** Checks Cloud Admin RBAC + IAM delete permissions before executing termination (`STHKB-4`) and writes immutable audit logs.

---

## 4. Non-Functional Requirements (NFRs)

- **Performance (`NFR-001`):** Parse `5 GB` CSV exports and update dashboards in `< 120 s`; interactive filters respond in `<= 2.0 s` under 50 concurrent users.
- **Security (`NFR-002`):** TLS 1.3 in transit, AES-256 at rest, strict RBAC separating FinOps Analyst and Cloud Administrator roles.
- **Reliability (`NFR-003`):** `>= 99.9%` monthly uptime; atomic transaction rollback on malformed/interrupted CSV batches.
- **Auditability (`NFR-004`):** Immutable structured JSON audit logs for all ingestions, alerts, telemetry warnings, and remediation actions.
