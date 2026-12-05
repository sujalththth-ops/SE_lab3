# Lab 3: Component Modelling & Architectural Pattern Selection

**Course:** Software Engineering Lab (UE24CS252AA) — Lab 3  
**Problem Statement #45:** Multi-Cloud Asset Cost Optimization Portal  
**Student:** Sujal T H | **SRN:** PES1UG24CS476  
**Institution:** Department of Computer Science & Engineering, PES University  

---

## Deliverable Artifacts Index

| Deliverable Item | File Name | Format | Description |
| :--- | :--- | :---: | :--- |
| **UML Component Diagram (High-Res)** | [**`Architecture_Diagram.png`**](./Architecture_Diagram.png) | PNG | 4-Tier Layered UML Component Diagram with 9 components and explicit ball-and-socket interfaces. |
| **UML Component Diagram (Vector)** | [**`Architecture_Diagram.pdf`**](./Architecture_Diagram.pdf) | PDF | Printable vector PDF export of the UML Component Diagram. |
| **Draw.io Source Model** | [**`Architecture_Diagram.drawio`**](./Architecture_Diagram.drawio) | XML / Draw.io | Editable Diagrams.net / Draw.io schema. |
| **Written Justification Document** | [**`Architecture_Justification_Document.docx`**](./Architecture_Justification_Document.docx) | Word (.docx) | Official 1-page architectural pattern selection & justification document. |
| **Written Justification Document (PDF)** | [**`Architecture_Justification_Document.pdf`**](./Architecture_Justification_Document.pdf) | PDF | Printable 1-page PDF justification document. |
| **Complete Architecture Specification** | [**`Architecture_Specification.md`**](./Architecture_Specification.md) | Markdown | Full technical specification with Mermaid diagram, interfaces, and NFR mechanisms. |
| **Full Specification PDF** | [**`Architecture_Specification.pdf`**](./Architecture_Specification.pdf) | PDF | Compiled specification report PDF. |

---

## UML Component Diagram Preview

![Multi-Cloud Asset Cost Optimization Portal — UML Component Architecture](./Architecture_Diagram.png)

---

## Architecture Selection & Justification Summary

> **Architecture Selection:** *"We chose a 4-Tier Layered Architecture (augmented with Event-Driven Alerting) for the Multi-Cloud Asset Cost Optimization Portal."*

1. **Modularity & Multi-Cloud Decoupling:** Isolates AWS, Azure, and GCP schema/telemetry adapters in Tier 4 so provider API differences or disabled project APIs (`STHKB-2`) never destabilize Tier 3 FinOps optimization logic.
2. **Workload Isolation (Batch vs. Interactive):** Separates streaming multi-GB CSV ingestion (`< 120 s`, `NFR-001`) from Redis-cached interactive dashboard reads (`<= 2.0 s`).
3. **Security Advantage:** TLS 1.3 edge termination, centralized JWT RBAC Guard, AES-256 persistence (`NFR-002`), and pre-flight Cloud Admin IAM permission checks (`STHKB-4`).
4. **Performance Benefit:** Chunked parallel CSV streaming prevents OOM on `5 GB` exports while pre-aggregated KPI caching guarantees sub-2s dashboard filtering.
