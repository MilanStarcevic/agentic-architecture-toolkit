---
document: 00-conventions
status: draft
owner: TBD
last_reviewed: TBD
---

# Conventions and architecture knowledge model

Define how humans and agents identify, understand, verify and maintain architectural information.

> Template: replace TBD and prompts with project evidence. Mark non-applicable sections N/A with a reason; disclose unknowns. Do not interpret instructional text as approved architecture.

## Record types and stable identity
Use the following prefixes with a project-scoped stable identifier (e.g. QR-001).
Never recycle an ID; locally meaningful prefixes can be namespaced in a multi-system estate.
Use one canonical definition, and reference it rather than duplicating policy.

| Prefix | Artifact | Meaning |
|---|---|---|
| STK | Stakeholder/role | Source of goals and concerns |
| GOAL | Business or architecture goal | Desired outcome |
| ASR | Architecturally significant requirement | Functional or other design-driving requirement |
| CON | Constraint / principle | Governing obligation or approved design rule |
| QR | Quality scenario | Measurable quality target |
| BB | Building block | Logical or runtime responsibility and ownership |
| IF | Interface / contract | Boundary, contract and ownership |
| FLOW | Runtime scenario | Interaction path, including failure behavior |
| DATA | Data asset | Information model and lifecycle responsibility |
| ENV | Environment / deployment boundary | Infrastructure and runtime placement |
| ADR | Architectural decision | Decision, alternatives and rationale |
| FF | Fitness function | Objective verification of one or more architectural properties |
| RISK | Risk / debt item | Uncertainty or liability |
| ASM | Assumption | Unverified expectation or premise |
| EX | Exception | Approved, time-limited deviation |
| EVD | Evidence | Observation, test result, metric, document or assessment |

## Metadata for independently managed records
Use YAML frontmatter for records in standalone files; for inline records use the same fields
in a table or structured bullet list below a stable ID heading. Metadata defines record
identity and routing, not semantics inferred from file location.

```yaml
id: "ADR-001"        # illustrative only
type: decision
title: "Example decision"
status: proposed     # type-specific lifecycle
owner: TBD
last_reviewed: TBD
related:
  - relation: addresses
    target: QR-001
sources: []         # durable link/path, revision/date, relevant section; no secret values
```

A record has a human title, an explicit statement, its scope, provenance and owner.
Use real relative Markdown links in indexes and narrative. Prefer structured metadata for
relations, and stable IDs for searching. Keep machine-friendly strings consistent.

## Canonical record locations
Respect existing project conventions. For a new project using the accompanying skills,
use the following default locations under `docs/architecture/`; create directories
only when first needed. Register real relative paths in the architecture index.
Do not treat template or fictional example IDs as live records.

| Directory | Records |
|---|---|
| `quality-scenarios/` | QR-NNN-slug.md |
| `decisions/` | ADR-NNN-slug.md |
| `fitness-functions/` | FF-NNN-slug.md |
| `evidence/` | EVD-NNN-slug.md (sanitized summaries / references) |
| `reviews/` | Dated draft architecture review reports (if requested) |

For project-specific prefixes or existing canonical paths, use those consistently.
Existing inline records are valid; migrate only when helpful and authorized.
Reserve new IDs by scanning the actual registry and canonical records. Resolve
duplicates, collisions or concurrent changes before assigning final IDs.

## Relationship vocabulary
| Relation | Example meaning |
|---|---|
| addresses | ASR → GOAL, QR → GOAL, ADR → ASR/QR/CON |
| governs | CON → BB/IF/DATA/ENV/FLOW, ADR → BB/IF/ENV |
| realizes | BB/IF/FLOW/ENV → ADR or ASR |
| depends_on | BB → BB, FLOW → IF |
| measures | FF → QR |
| enforces | FF → CON/ADR |
| produces | FF → EVD |
| evidences | EVD → FF or directly observed record |
| threatens | RISK → GOAL/QR/ADR |
| mitigates | ADR/FF → RISK |
| exempts | EX → CON/FF |
| supersedes | ADR → ADR |
| conflicts_with | Any → any; requires resolution |

Relations are directed; derive reverse links rather than duplicating them. Multiple targets
are allowed. If a requirement is not objectively automatable, link a manual review or explicit
coverage gap instead of falsely claiming enforcement.

## Lifecycle and provenance
- Requirement/constraint/quality goal: draft → proposed → approved → superseded/retired.
- Decision: proposed → accepted/rejected → superseded/deprecated.
- Fitness function: proposed → implemented → validated → active → retired.
  Implementation authorization and activation approval are separate from lifecycle status.
  Implementation authorization records who approved the exact specification revision,
  scope, criteria and execution context; a control remains proposed until implemented.
  Activation approval and actual activation evidence are needed to mark it active.
  For a material revision of an active control, preserve the current active version
  until an authorized replacement is validated and activated. A passed verifier
  self-test is not evidence that the actual system satisfies its architectural quality.
- Exception: requested → approved/rejected → expired/revoked.
- Evidence: recorded with immutable timestamp/revision and pass/fail/inconclusive/not-run
  outcome where relevant. Never imply a planned check already passed.
- Other records: draft → reviewed → approved where applicable; mark stale or superseded as needed.

Differentiate **intent** (target approved design), **actual** (observed state with source/date),
**proposal** (not binding), and **assumption** (unconfirmed). An architecture may contain all four;
a diagram must state which it represents. Treat invalid, stale or inconclusive evidence as
a reporting condition, never as proof of conformance.

## Authority and conflict handling
1. Applicable legal, regulatory, contractual and mandatory enterprise obligations.
2. Approved project constraints, architecture requirements and accepted decisions within scope.
3. Approved cross-cutting guidance and component-specific contracts within their delegated scope.
4. Recommendations, drafts and inferred implementation conventions (non-binding).
Specific scope and formally approved exceptions matter; precedence does not resolve every conflict.
Flag conflicts to the responsible owner; do not overwrite intent based on implementation.
Code/configuration/telemetry provide evidence of current state, not policy authority.

## Documentation and context budget
- Keep entry files concise. One durable concept/decision/quality scenario per record when useful.
- Prefer Markdown tables, bullets and text-based models (Mermaid, PlantUML, C4 DSL) to image-only files.
  Include a concise textual description of boundaries, direction and semantics; link model sources.
- Reference executable artifacts (OpenAPI, IaC, policies, tests, dashboards) in their actual locations.
  Do not copy their full contents into multiple docs.
- Each material assertion: source link or rationale; reviewers should distinguish observed and intended state.
- Omit trivial details derivable from code unless necessary for architectural understanding.
- Use TBD for unknown data, N/A with rationale for non-applicable sections, and explicitly track
  material unknowns with an owner and next step. Never treat blanks as passing a review.
- Update links and affected records with architecture-significant changes. Keep confidential material
  out of the repository, or link to approved access-controlled sources.
