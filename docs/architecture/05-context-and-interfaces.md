---
document: 05-context-and-interfaces
status: draft
owner: TBD
last_reviewed: TBD
---

# System context and interfaces

Define external boundaries, relationships, contracts and trust assumptions.

> Template: replace TBD and prompts with project evidence. Mark non-applicable sections N/A with a reason; disclose unknowns. Do not interpret instructional text as approved architecture.

## Business and technical context
- Context / landscape diagram with actors, systems, boundaries, direction and responsibilities.
- Distinguish in-scope, out-of-scope, third-party, shared and regulated boundaries.
- External services and organizations: commitments, availability, access and ownership.

## Interface register
| IF ID | Consumer → provider | Purpose | Interaction / protocol | Data classification | Owner | Contract/source | Status |
|---|---|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD |

For significant boundary contracts, use [interface template](templates/interface.md).
Reference versioned OpenAPI, AsyncAPI, schema, event, file or protocol definitions as applicable.
Document sync/async behavior, authentication/authorization, error semantics, retries, idempotency,
versioning, data retention/transfer, rate limits, availability and compatibility expectations.

## External dependencies and shared responsibility
Identify failure behavior, SLAs/SLOs, integration tests, ownership, external evidence sources
and exit/contingency approach. Link relevant BB, FLOW, DATA, QR, CON, ADR and FF IDs.
