---
document: 08-data-and-information
status: draft
owner: TBD
last_reviewed: TBD
---

# Data and information architecture

Describe authoritative data models, ownership, lifecycle, consistency and movement.

> Template: replace TBD and prompts with project evidence. Mark non-applicable sections N/A with a reason; disclose unknowns. Do not interpret instructional text as approved architecture.

## Information model
Show major business entities, relationships, invariants, identity, semantics, cardinality if
important and reference glossary. Link authoritative data schemas; avoid duplicating field lists.

## Data asset register
| DATA ID | Asset / purpose | Owner / source of truth | Classification | Store / region | Consumers | Retention and lifecycle | Schema/source |
|---|---|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD |

## Data management
- Ownership, access patterns, governance, lineage and transformations.
- Storage models, transactions, consistency, ordering, synchronization and caching.
- Data classification, privacy, access control, encryption, residency, cross-border transfer,
  retention/deletion, backups, archival and recovery.
- Data quality, reconciliation, correction, migrations, versioning and compatibility.
- Dependencies, auditability, data sovereignty and shared responsibilities.

Provide logical and physical/data-flow views as required. Link DATA, BB, IF, FLOW, QR,
ADR and FF IDs. Record unresolved obligations rather than claiming compliance.
