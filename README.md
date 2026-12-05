# Multi-Cloud Asset Cost Optimization Portal — Individual Project Assignment (Lab 3)

**Course:** Software Engineering Lab (UE24CS252AA) — Individual Project Deliverables  
**Problem Statement #45:** Multi-Cloud Asset Cost Optimization Portal  
**Domain:** Developer Tools & IT Operations  

---

## Student Details

| Attribute | Details |
| :--- | :--- |
| **Student Name** | **Sujal T H** |
| **SRN** | **PES1UG24CS476** |
| **Department / Institution** | Department of Computer Science & Engineering, PES University |
| **Individual Lab 3 Repository** | [sujalththth-ops/SE_lab3](https://github.com/sujalththth-ops/SE_lab3) |
| **Upstream Lab 1 Repository** | [Lab1_activity_Sujal_PES1UG24CS476](https://github.com/sujalththth-ops/Lab1_activity_Sujal_PES1UG24CS476) |
| **Upstream Lab 2 Repository** | [SElab2](https://github.com/sujalththth-ops/SElab2) |
| **Jira Agile Workspaces** | `Sujal_t_h_kanban`, `Sujal_t_h_Scrum`, `Sujal_t_h_kanban_bug` |

---

## About the Project

The **Multi-Cloud Asset Cost Optimization Portal** is a FinOps analytics and governance platform designed to unify cloud cost management across **AWS, Microsoft Azure, and Google Cloud Platform (GCP)**:

- **Multi-Cloud Billing CSV Ingestion & Categorization (`FR-001`, `FR-002`):** Streams multi-gigabyte billing exports (`<= 5 GB` in `< 120 s`), validates mandatory schemas with atomic rollback, and categorizes costs by cloud service and project tag.
- **Unattached Storage & Idle Compute Detection (`FR-003`, `FR-004`):** Flags orphaned storage volumes (`>= 7` days) and running compute instances with `< 5%` average CPU utilization over 14 days, while explicitly surfacing missing monitoring agents (`STHKB-1`), disabled project APIs (`STHKB-2`), and stopped VMs (`STHKB-3`).
- **Budget Monitoring & Breach Alerting (`FR-005`):** Configures monthly project budget limits and dispatches automated `80%` Warning and `100%` Critical breach alerts via Email, Slack, or Webhook.
- **Interactive Dashboard & IAM-Guarded Remediation (`FR-006`, `FR-007`):** Enables FinOps Analysts and Cloud Administrators to filter savings opportunities, verify IAM termination rights (`STHKB-4`), and log immutable audit trails.

---

## Repository Structure

```text
SElab3/
├── README.md                                       # Master project documentation
├── .gitignore                                      # Python & IDE ignore rules
│
├── 1-RE/                                           # Requirements Engineering & RTM
│   ├── FR_and_NFR.md                               # Functional (FR-001..007) & Non-Functional (NFR-001..004)
│   ├── RTM_Table.md                                # Bidirectional Requirements Traceability Matrix
│   └── Requirements_Engineering_and_RTM.pdf        # Compiled printable RE & RTM deliverable
│
├── 2-Architectural_Diagram/                        # 4-Tier Layered Architecture & UML Component Model
│   ├── README.md                                   # Architecture summary & preview
│   ├── Architecture_Diagram.png                    # High-res UML Component Diagram (PNG)
│   ├── Architecture_Diagram.pdf                    # Vector UML Component Diagram (PDF)
│   ├── Architecture_Diagram.drawio                 # Editable Draw.io XML model
│   ├── Architecture_Justification_Document.docx    # 1-page architectural justification (Word)
│   ├── Architecture_Justification_Document.pdf     # 1-page architectural justification (PDF)
│   ├── Architecture_Specification.md               # Technical subsystem & interface specification
│   └── Architecture_Specification.pdf              # Compiled specification PDF
│
├── 3-Project_Creational_Screenshots/               # GitHub & Lab 2 Jira Evidence
│   ├── README.md                                   # Evidence inventory
│   ├── github/                                     # Upstream Lab 1 & Lab 2 GitHub screenshots
│   └── jira/                                       # 10 extracted Jira screenshots + 3 Lab 2 PDF reports
│
├── 4-SRS_and_Work_Breakdown_Steps/                 # IEEE 830 SRS & WBS Plan
│   ├── SRS_Document.md                             # IEEE Std 830-1998 SRS
│   ├── Work_Breakdown_Structure.md                 # 6-phase WBS (29 core story points) & Gantt chart
│   └── SRS_and_Work_Breakdown_Steps.pdf            # Compiled printable SRS & WBS PDF
│
├── 5-Github_Copilot_Generated_Code/                # Core FinOps Domain Engine & Defect Fixes
│   ├── finops_cost_optimizer.py                    # Python FinOps engine + 5-check verification suite
│   └── copilot_prompt_evidence.md                  # Copilot prompt journal & test output
│
└── 6-Software_Testing_Tools/                       # Vibe Coding Bug Fix & Automated Testing
    ├── README.md                                   # Testing instructions & before/after results
    ├── cloud_cost_quest.py                         # Interactive CloudOps Cost Quest app (patched)
    ├── test_cloud_cost_quest.py                    # 4 automated unittest cases
    ├── app_patch.diff                              # Minimal off-by-one streak fix diff
    └── vibe_coding_bugfix_guide.md                 # Vibe coding diagnosis & retest log
```

---

## Deliverable Map & Summary

| Folder | Deliverable Area | Key Contents |
| :--- | :--- | :--- |
| [**`1-RE`**](./1-RE) | **Requirements Engineering & RTM** | 7 FRs + 4 NFRs traced across Lab 1 Use Cases (`UC-01`–`UC-08`), Lab 2 Jira IDs (`STHK-1`–`11`, `STHKB-1`–`4`), Architecture, WBS, and Test Cases. |
| [**`2-Architectural_Diagram`**](./2-Architectural_Diagram) | **Architecture & Component Modelling** | 4-Tier Layered Architecture with Event-Driven Alerting, 9 UML components, ball-and-socket interfaces, 1-page justification (`.docx`/`.pdf`), and `.drawio` source. |
| [**`3-Project_Creational_Screenshots`**](./3-Project_Creational_Screenshots) | **GitHub & Jira Evidence** | GitHub screenshots for `Lab1_activity_Sujal_PES1UG24CS476` & `SElab2`, 10 Jira Kanban/Scrum/Bug screenshots, and all 3 Lab 2 PDF reports. |
| [**`4-SRS_and_Work_Breakdown_Steps`**](./4-SRS_and_Work_Breakdown_Steps) | **IEEE 830 SRS & WBS** | Complete IEEE Std 830-1998 SRS, 6-phase WBS dictionary (21 work packages), Mermaid Gantt schedule, and Risk Matrix. |
| [**`5-Github_Copilot_Generated_Code`**](./5-Github_Copilot_Generated_Code) | **Copilot FinOps Core Engine** | [`finops_cost_optimizer.py`](./5-Github_Copilot_Generated_Code/finops_cost_optimizer.py) implementing CSV ingestion, tag categorization, unattached storage, `< 5%` CPU idle detection, budget alerts, and fixes for `STHKB-1`–`STHKB-4` (5/5 checks passed). |
| [**`6-Software_Testing_Tools`**](./6-Software_Testing_Tools) | **Software Testing & Vibe Coding** | [`cloud_cost_quest.py`](./6-Software_Testing_Tools/cloud_cost_quest.py) + 4 `unittest` cases ([`test_cloud_cost_quest.py`](./6-Software_Testing_Tools/test_cloud_cost_quest.py)), off-by-one patch [`app_patch.diff`](./6-Software_Testing_Tools/app_patch.diff) (`> 3` → `>= 3`), 4/4 tests passing. |

---

## UML Component Architecture Preview

![4-Tier Layered Architecture — Multi-Cloud Asset Cost Optimization Portal](./2-Architectural_Diagram/Architecture_Diagram.png)

---

## Verification Commands

```bash
# 1. Verify FinOps Core Domain Engine & Lab 2 Defect Fixes (STHKB-1..4)
python 5-Github_Copilot_Generated_Code/finops_cost_optimizer.py

# 2. Verify Software Testing Suite (4/4 Unit Tests)
cd 6-Software_Testing_Tools
python test_cloud_cost_quest.py
```
