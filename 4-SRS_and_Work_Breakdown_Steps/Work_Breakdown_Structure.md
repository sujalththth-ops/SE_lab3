# Work Breakdown Structure (WBS) & Engineering Project Plan

**Project:** Multi-Cloud Asset Cost Optimization Portal (Problem Statement #45)  
**Student:** Sujal T H | **SRN:** PES1UG24CS476  
**Course:** Software Engineering Lab (UE24CS252AA) — Individual Project Assignment  
**Institution:** PES University, Department of Computer Science & Engineering  

---

## 1. Hierarchical Work Breakdown Structure (WBS)

```text
1.0 Multi-Cloud Asset Cost Optimization Portal (Problem Statement #45)
│
├── 1.1 Phase 1: Inception & Requirements Engineering (Lab 1)
│   ├── 1.1.1 Stakeholder Analysis (FinOps Analyst, Cloud Admin, Cloud Providers, Alert Service)
│   ├── 1.1.2 Functional & Non-Functional Requirements Specification (FR-001..007, NFR-001..004)
│   ├── 1.1.3 Bidirectional Requirements Traceability Matrix (1-RE/RTM_Table.md)
│   ├── 1.1.4 UML Use-Case Diagram Modeling (UC-01..UC-08 with «include» and «extend»)
│   └── 1.1.5 Core Use-Case Flow Specification (UC-01: Billing CSV Ingestion & Idle Compute)
│
├── 1.2 Phase 2: Agile Project Planning & Jira Setup (Lab 2)
│   ├── 1.2.1 Kanban Workspace & 4 Epics Creation (Sujal_t_h_kanban: STHK-8..STHK-11)
│   ├── 1.2.2 Scrum Product Backlog & Fibonacci Estimation (Sujal_t_h_Scrum: 29 Story Points)
│   ├── 1.2.3 Sprint 1 Simulation & Burnup Chart (STHS Sprint 1: FR-001, FR-002, FR-003 = 15 pts)
│   └── 1.2.4 Jira Bug Tracking Workspace & Defect Logging (Sujal_t_h_kanban_bug: STHKB-1..4)
│
├── 1.3 Phase 3: Architectural Design & Component Modelling (Lab 3)
│   ├── 1.3.1 4-Tier Layered Architecture Selection & Justification Document
│   ├── 1.3.2 UML Component Diagram with Ball-and-Socket Interfaces (PNG, PDF, Draw.io)
│   └── 1.3.3 Security & Performance Architecture Realization (TLS 1.3, AES-256, Streaming/Redis)
│
├── 1.4 Phase 4: Core FinOps Engine & Copilot Implementation (Lab 3)
│   ├── 1.4.1 Copilot Prompt Engineering & Domain Entity Scaffolding
│   ├── 1.4.2 Multi-Cloud Billing CSV Ingestion, Tag Categorization & Rollback (FR-001, FR-002, NFR-003)
│   ├── 1.4.3 Unattached Storage Volume Detector & Savings Estimator (FR-003)
│   ├── 1.4.4 Idle Compute Detector & Telemetry Defect Fixes (FR-004, STHKB-1, STHKB-2, STHKB-3)
│   ├── 1.4.5 Budget Threshold Monitor & Alert Dispatcher (FR-005)
│   └── 1.4.6 Asset Remediation IAM Guard & Audit Trail (FR-007, STHKB-4, NFR-004)
│
├── 1.5 Phase 5: Software Testing Tools & Vibe Coding Bug Fix (Lab 3)
│   ├── 1.5.1 CloudOps Cost Quest Interactive Application & 4 Unit Test Cases
│   ├── 1.5.2 Baseline Test Execution & Off-by-One Streak Bug Identification
│   ├── 1.5.3 Vibe Coding AI Prompting & Minimal Patch Generation (app_patch.diff)
│   └── 1.5.4 Regression Retesting (4/4 Unit Tests Passing)
│
└── 1.6 Phase 6: Release Engineering & Master Repository Delivery
    ├── 1.6.1 IEEE 830 SRS & WBS Master PDF Compilation
    ├── 1.6.2 Six-Folder Deliverable Organization (1-RE through 6-Software_Testing_Tools)
    └── 1.6.3 GitHub Repository Creation & Final Push (sujalththth-ops/SE_lab3)
```

---

## 2. Work Package Dictionary & Story Point Allocations

| WP ID | Work Package Title | Phase | Deliverable Artifact | Story Points (Fibonacci) | Predecessors | Status |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: |
| **WP-1.1** | Stakeholder & Domain Charter | 1 | Problem Statement #45 Summary | 2 | None | **Done** |
| **WP-1.2** | FR & NFR Specification | 1 | `1-RE/FR_and_NFR.md` | 3 | WP-1.1 | **Done** |
| **WP-1.3** | Bidirectional RTM Table | 1 | `1-RE/RTM_Table.md`, PDF | 3 | WP-1.2 | **Done** |
| **WP-1.4** | UML Use-Case Diagram & Flow | 1 | `UML_Use_Case_Diagram.pdf`, Flow Doc | 5 | WP-1.2 | **Done** |
| **WP-2.1** | Jira Kanban & Epics Setup | 2 | `Sujal_t_h_kanban` (`STHK-8`..`11`) | 3 | WP-1.3 | **Done** |
| **WP-2.2** | Scrum Backlog (29 Story Points) | 2 | `Sujal_t_h_Scrum` (`STHS-1`..`7`) | 3 | WP-2.1 | **Done** |
| **WP-2.3** | Sprint 1 Simulation & Burnup | 2 | `STHS Sprint 1` (15 pts Done) | 5 | WP-2.2 | **Done** |
| **WP-2.4** | Bug Tracker Setup (`STHKB-1`..`4`) | 2 | `Sujal_t_h_kanban_bug` Report | 3 | WP-2.3 | **Done** |
| **WP-3.1** | 4-Tier Architecture Design | 3 | `Architecture_Specification.md` | 5 | WP-1.4 | **Done** |
| **WP-3.2** | UML Component Diagram & Justification | 3 | `Architecture_Diagram.*`, Justification | 3 | WP-3.1 | **Done** |
| **WP-4.1** | Copilot Prompting & Scaffolding | 4 | `copilot_prompt_evidence.md` | 3 | WP-3.2 | **Done** |
| **WP-4.2** | CSV Ingestion & Cost Categorization | 4 | `finops_cost_optimizer.py` (`FR-001`/`002`) | 5 | WP-4.1 | **Done** |
| **WP-4.3** | Unattached Storage Detection | 4 | `finops_cost_optimizer.py` (`FR-003`) | 5 | WP-4.1 | **Done** |
| **WP-4.4** | Idle Compute & `STHKB-1..3` Fixes | 4 | `finops_cost_optimizer.py` (`FR-004`) | 5 | WP-4.1 | **Done** |
| **WP-4.5** | Budget Monitor & Alert Dispatch | 4 | `finops_cost_optimizer.py` (`FR-005`) | 3 | WP-4.2 | **Done** |
| **WP-4.6** | Remediation IAM Guard (`STHKB-4` Fix) | 4 | `finops_cost_optimizer.py` (`FR-007`) | 3 | WP-4.4 | **Done** |
| **WP-5.1** | CloudOps Cost Quest & 4 Unit Tests | 5 | `cloud_cost_quest.py`, `test_*.py` | 3 | WP-4.6 | **Done** |
| **WP-5.2** | Vibe Coding Bug Fix & Patch Diff | 5 | `app_patch.diff`, Vibe Guide | 3 | WP-5.1 | **Done** |
| **WP-5.3** | Regression Retest Verification | 5 | 4/4 Passing Test Run | 2 | WP-5.2 | **Done** |
| **WP-6.1** | Master README & 6-Folder Structure | 6 | Root `README.md`, Compiled PDFs | 3 | WP-5.3 | **Done** |
| **WP-6.2** | GitHub Repo Creation & Push | 6 | `sujalththth-ops/SE_lab3` | 1 | WP-6.1 | **Done** |

---

## 3. Project Schedule & Milestone Gantt Chart

```mermaid
gantt
    title Engineering Project Schedule: Multi-Cloud Asset Cost Optimization Portal
    dateFormat  YYYY-MM-DD
    section Phase 1: Inception & RE
    Stakeholder & Domain Analysis       :done,    p1a, 2026-08-25, 2026-08-27
    FR & NFR Formulation (Lab 1)        :done,    p1b, 2026-08-28, 2026-08-30
    UML Use Case & Flow Spec            :done,    p1c, 2026-08-31, 2026-09-02
    section Phase 2: Agile Jira Setup
    Kanban & Scrum Setup (29 pts)       :done,    p2a, 2026-09-03, 2026-09-06
    STHS Sprint 1 Simulation & Burnup   :done,    p2b, 2026-09-07, 2026-09-17
    Bug Tracker Backlog (STHKB-1..4)    :done,    p2c, 2026-09-18, 2026-09-21
    section Phase 3: Architecture
    4-Tier Layered Architecture         :done,    p3a, 2026-09-22, 2026-09-25
    Component Diagram & Justification   :done,    p3b, 2026-09-26, 2026-09-28
    section Phase 4: Core Engine
    Copilot FinOps Core Engine          :done,    p4a, 2026-09-29, 2026-10-02
    Jira Defect Fixes (STHKB-1..4)      :done,    p4b, 2026-10-03, 2026-10-05
    section Phase 5: Software Testing
    Test Suite & Vibe Coding Patch      :done,    p5a, 2026-10-06, 2026-10-08
    section Phase 6: Release
    SRS/WBS Compilation & SElab3 Push   :active,  p6a, 2026-12-05, 2026-12-05
```

---

## 4. Risk Management & Mitigation Matrix

| Risk ID | Risk Description | Probability | Impact | Mitigation Strategy |
| :--- | :--- | :---: | :---: | :--- |
| **R-01** | Unmonitored VMs (`"No Data"`) silently classified as active, hiding idle savings (`STHKB-1`). | High | **High** | Emit `UNMONITORED_WARNING` diagnostic flag and inspect billing/uptime fallback signals. |
| **R-02** | Disabled cloud monitoring APIs in a project crashing entire multi-project batch (`STHKB-2`). | Medium | **High** | Isolate per-project telemetry fetch with `API_DISABLED` catch-and-skip resilience. |
| **R-03** | Stopped VMs distorting 14-day active CPU averages (`STHKB-3`). | Medium | Medium | Filter active CPU averaging strictly to `RUNNING` instances; route stopped VMs to storage-only checks. |
| **R-04** | Unauthorized or insufficient IAM termination requests failing mid-remediation (`STHKB-4`). | Medium | **High** | Enforce pre-flight RBAC (`Cloud Administrator`) and IAM permission check returning `403 Forbidden` + audit log. |
| **R-05** | Multi-GB CSV upload exhausting server memory or corrupting partial DB state (`NFR-001`/`003`). | Medium | **High** | Stream CSVs in chunks and wrap each batch in an atomic rollback transaction. |
