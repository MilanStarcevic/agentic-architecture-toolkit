---
document: 03-quality-attributes
status: draft
owner: TBD
last_reviewed: TBD
---

# Quality attributes and measurable scenarios

Capture architecture-relevant quality in concrete and testable terms. Use the quality model as a coverage checklist, not a requirement that every category has identical priority.

> Template: replace TBD and prompts with project evidence. Mark non-applicable sections N/A with a reason; disclose unknowns. Do not interpret instructional text as approved architecture.

## Priorities and trade-offs
List the top 3–5 drivers with stakeholder rationale. Identify tensions (performance vs cost,
security vs interaction, consistency vs availability, etc.) and negotiated acceptance.
Do not create arbitrary targets from architectural preference.

## Quality characteristic coverage
Review the ISO/IEC 25010:2023 product quality characteristics, then project-specific concerns.
For each, record applicability, priority, applicable QR IDs or rationale for N/A/unknown.

| Characteristic | Questions to elicit scenarios | Applicable / QR IDs / rationale |
|---|---|---|
| Functional suitability | Correctness, completeness and significant business behavior? | TBD |
| Performance efficiency | Latency, throughput, capacity and resource efficiency? | TBD |
| Compatibility | Interoperability, coexistence, version/contract compatibility? | TBD |
| Interaction capability | Accessibility, learnability, error prevention, user experience? | TBD |
| Reliability | Availability, fault tolerance, recovery and data durability? | TBD |
| Security | Confidentiality, integrity, identity, authorization, accountability? | TBD |
| Maintainability | Modularity, adaptability of code, diagnosability and testability? | TBD |
| Flexibility | Adaptability, scalability, deployability and replaceability? | TBD |
| Safety | Hazards, risk reduction and safe failure? | TBD |
| Additional: operability and support | Detection, diagnosability, on-call, restore and rollback? | TBD |
| Additional: privacy/compliance | Data handling, lawful obligations, auditability, residency? | TBD |
| Additional: cost and sustainability | Cost/transaction, utilization, energy/carbon where measurable? | TBD |
| Additional: evolvability and vendor exit | Upgrade, migration, time/cost to change, portability? | TBD |

Additional rows are project concern lenses, not official ISO characteristic names; deduplicate
overlapping goals and scenarios.

## Quality scenario register
| QR ID | Attribute | Short scenario and measurable target | Priority | Owner / authority | Verification | Status |
|---|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD | TBD |

Use [quality scenario template](templates/quality-scenario.md) for each material QR:
source/stimulus, artifact, environment, response, measure, unit, workload, threshold,
measurement window, tolerance and evidence. Specify baseline and target separately.
A target without a defined context is not a complete scenario.

## Verification coverage
For each approved QR, map one or more FF IDs in [governance](14-governance.md), including
manual evidence where automation is impractical. List gaps, measurement limitations,
dependencies, trade-off decisions and accountable owners.
