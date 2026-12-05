# Architectural Specification & Design Document

**System:** Multi-Cloud Asset Cost Optimization Portal  
**Problem Statement #45** | **Domain:** Developer Tools & IT Operations  
**Student:** Sujal T H | **SRN:** PES1UG24CS476  
**Institution:** PES University, Department of Computer Science & Engineering  

---

## 1. Architectural Style Selection & Justification

### 1.1 Selected Architectural Style: 4-Tier Layered Architecture with Event-Driven Alerting
> **"We chose a 4-Tier Layered Architecture (augmented with Event-Driven Alerting) for the Multi-Cloud Asset Cost Optimization Portal."**

The portal separates responsibilities cleanly across four horizontal tiers:
1. **Tier 1 — Presentation Layer:** `FinOps & Admin Portal UI` (Interactive React/TypeScript FinOps dashboard, CSV upload console, and Cloud Admin remediation queue).
2. **Tier 2 — API Gateway & Security Layer:** `API Gateway & RBAC Guard` (TLS 1.3 termination, JWT validation, and strict role isolation between `FinOps Analyst` and `Cloud Administrator`).
3. **Tier 3 — Domain Services Layer:**
   - `Billing Ingestion & Categorization Service` (`FR-001`, `FR-002`, `NFR-001`, `NFR-003`)
   - `Asset Optimization Engine` (`FR-003`, `FR-004` — resolves `STHKB-1`, `STHKB-2`, `STHKB-3`)
   - `Budget Monitor & Alert Service` (`FR-005` — event-driven `80%`/`100%` breach triggers)
   - `Remediation & Audit Service` (`FR-007`, `NFR-004` — resolves `STHKB-4`)
4. **Tier 4 — Persistence & External Integration Layer:**
   - `FinOps Analytics & Audit DB` (PostgreSQL with AES-256 encryption + Redis KPI cache)
   - `Cloud Provider Adapter` (AWS CUR / Azure Cost Export / GCP Billing & Telemetry APIs)
   - `Alert Notification Adapter` (Email SMTP / Slack / Webhook dispatcher)

### 1.2 Scenario-Driven Reasons
1. **Decoupling Heterogeneous Cloud Providers:** AWS, Azure, and GCP emit different billing CSV schemas and monitoring APIs. Isolating provider-specific parsing and telemetry adapters in Tier 4 protects Tier 3 FinOps cost rules (`< 5%` CPU over 14 days, `>= 7` days unattached storage) from upstream cloud API changes and disabled-API faults (`STHKB-2`).
2. **Isolating Heavy Multi-GB Batch Ingestion from Interactive Queries:** Parsing up to `5 GB` billing CSVs (`NFR-001`) executes in streaming ingestion workers inside `Billing Ingestion & Categorization Service` without blocking interactive dashboard queries served from Redis KPI caches in `<= 2.0 s`.

---

## 2. Component Interaction Diagram

```mermaid
graph TD
    subgraph L1 ["1. Presentation Layer"]
        UI["FinOps & Admin Portal UI<br/>(Dashboard, CSV Upload, Remediation Queue)"]
    end

    subgraph L2 ["2. API Gateway & Security Layer"]
        GW["API Gateway & RBAC Guard<br/>(TLS 1.3, JWT Auth, Role Enforcement)"]
    end

    subgraph L3 ["3. Domain Services Layer"]
        ING["Billing Ingestion & Categorization Service<br/>(FR-001, FR-002, Atomic Rollback)"]
        OPT["Asset Optimization Engine<br/>(FR-003, FR-004, STHKB-1..3 Fixes)"]
        BUD["Budget Monitor & Alert Service<br/>(FR-005, 80% / 100% Thresholds)"]
        REM["Remediation & Audit Service<br/>(FR-007, IAM Check, STHKB-4 Fix)"]
    end

    subgraph L4 ["4. Persistence & Integration Layer"]
        DB[("FinOps Analytics & Audit DB<br/>PostgreSQL AES-256 + Redis Cache")]
        CLD["Cloud Provider Adapter<br/>(AWS / Azure / GCP CSV & Telemetry)"]
        NOTIF["Alert Notification Adapter<br/>(Email / Slack / Webhook)"]
    end

    UI -->|"HTTPS / TLS 1.3"| GW
    GW --> ING
    GW --> OPT
    GW --> BUD
    GW --> REM

    ING --> DB
    ING --> CLD
    ING -.->|"Spend Updated Event"| BUD

    OPT --> DB
    OPT --> CLD

    BUD --> DB
    BUD -.->|"Breach Event >= 80%"| NOTIF

    REM --> DB
    REM --> CLD
```

---

## 3. Core Component & Interface Specifications

| Component | Layer | Provided Interface (Ball) | Required Interfaces (Sockets) | Responsibilities & Defect Mitigations |
| :--- | :--- | :--- | :--- | :--- |
| **FinOps & Admin Portal UI** | Presentation | — | `Portal API Interface` | Renders cost breakdowns, CSV upload wizard, and remediation action views. |
| **API Gateway & RBAC Guard** | Security / Edge | `Portal API Interface` | `Ingestion`, `Optimization`, `Budget Alert`, `Remediation` | Enforces TLS 1.3 and JWT role claims separating Analyst vs. Admin privileges. |
| **Billing Ingestion & Categorization** | Domain | `Ingestion Interface` | `Data Store`, `Cloud Adapter` | Streams multi-GB CSVs, validates schemas, tags untagged costs, rolls back on errors (`NFR-003`). |
| **Asset Optimization Engine** | Domain | `Optimization Interface` | `Data Store`, `Cloud Adapter` | Flags `< 5%` CPU VMs & unattached disks; flags missing agents (`STHKB-1`), skips disabled APIs (`STHKB-2`), excludes stopped VMs (`STHKB-3`). |
| **Budget Monitor & Alert Service** | Domain | `Budget Alert Interface` | `Data Store`, `Notification` | Evaluates project budgets against actual/forecasted spend; fires 80% Warning / 100% Critical alerts in `< 60 s`. |
| **Remediation & Audit Service** | Domain | `Remediation Interface` | `Data Store`, `Cloud Adapter` | Pre-checks Cloud Admin IAM termination rights (`STHKB-4` fix) before actioning and logs immutable audit trail (`NFR-004`). |
| **FinOps Analytics & Audit DB** | Data | `Data Store Interface` | — | Stores AES-256 encrypted billing records, audit logs, and Redis KPI aggregates. |
| **Cloud Provider Adapter** | Integration | `Cloud Adapter Interface` | — | Uniform adapter over AWS CUR, Azure Cost Export, and GCP Billing/Stackdriver APIs. |
| **Alert Notification Adapter** | Integration | `Notification Interface` | — | Delivers formatted budget breach notifications via Email, Slack, and Webhooks. |

---

## 4. Non-Functional Quality Attribute Realization

- **Performance (`NFR-001`):** Chunked parallel CSV streaming avoids loading `5 GB` files into memory and completes dashboard refresh in `< 120 s`. Pre-computed Redis KPIs serve interactive dashboard filters in `<= 2.0 s`.
- **Security (`NFR-002`):** Edge TLS 1.3, AES-256 database encryption, and centralized RBAC + IAM pre-flight validation prevent unauthorized cloud resource termination (`STHKB-4`).
- **Reliability (`NFR-003`):** Atomic database transactions wrap every CSV ingestion batch; malformed headers or mid-stream faults roll back completely without corrupting historical billing data.
- **Auditability (`NFR-004`):** Append-only JSON audit logging captures every ingestion summary, telemetry diagnostic (`STHKB-1..3`), alert dispatch, and remediation action.
