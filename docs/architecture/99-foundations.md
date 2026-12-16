# Foundations, coverage mapping and design rationale

This framework is an original synthesis optimized for repository-based collaboration,
not an assertion of conformance to the cited standards. The precise sections, metadata,
status conventions, relationship vocabulary and agent workflows are proposed additions.
No licensed standard text is reproduced.

## Foundations
| Reference | Contribution to this framework |
|---|---|
| [arc42 overview](https://arc42.org/overview/) and [method](https://arc42.org/method/) | A practical comprehensive documentation structure, goals, constraints, strategy, multiple views, decisions, quality and risk |
| [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) | Conceptual grounding: stakeholders, concerns, architectural description, views/viewpoints and their relationships |
| [SEI Views and Beyond](https://www.sei.cmu.edu/library/views-and-beyond-collection/) | Select relevant views, capture element/interfaces/behavior and cross-view information |
| [Rozanski & Woods — Viewpoints and Perspectives](https://www.viewpoints-and-perspectives.info/home/viewpoints/) | Explicit functional, information, concurrency, development, deployment and operations views and quality perspectives |
| [Simon Brown — The Software Guidebook](https://leanpub.com/documenting-software-architecture) | Lightweight developer-oriented guidebook, covering operation, data, decisions and related system knowledge |
| [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html) | Systematic product-quality characteristic coverage; use scenarios to make qualities measurable |
| [MADR](https://adr.github.io/madr/) | Markdown decision records including context, alternatives, trade-offs and confirmation |
| [Building Evolutionary Architectures](https://www.oreilly.com/library/view/building-evolutionary-architectures/9781491986356/ch02.html) | Continuous architectural verification, fitness functions and their classification dimensions |
| [Claude Code: Project instructions](https://code.claude.com/docs/en/memory) and [AGENTS.md](https://agents.md/) | Compact agent entry point, on-demand context retrieval, tool-neutral project instructions |
| [Claude Code: Project skills](https://code.claude.com/docs/en/skills) | Human-invoked workflows with on-demand SKILL.md files |

## Coverage map

| arc42 section | Proposed documentation |
|---|---|
| 1. Introduction and goals | 01 Purpose/scope, 02 Drivers, 03 Quality |
| 2. Constraints | 02 Drivers/constraints |
| 3. Context and scope | 01 Purpose, 05 Context/interfaces |
| 4. Solution strategy | 04 Strategy |
| 5. Building block view | 06 Building blocks |
| 6. Runtime view | 07 Runtime |
| 7. Deployment view | 09 Deployment |
| 8. Cross-cutting concepts | 08 Information, 10 Cross-cutting, 11 Development, 12 Operations |
| 9. Architecture decisions | 13 Decision register / ADR records |
| 10. Quality requirements | 03 Quality, 14 Governance |
| 11. Risks and technical debt | 15 Risk/evolution |
| 12. Glossary | 16 Glossary |

## Deliberate extensions
- Information, development/delivery and operational viewpoints are explicit to prevent
  teams or agents from overlooking architecture that spans beyond source code.
- A stakeholder/goal/driver/decision/view/verification/evidence relationship model
  enables retrieval, change-impact reasoning and coverage review.
- Explicit statuses and owner/source fields distinguish intended design, actual observed behavior,
  recommendations and uncertainty.
- Fitness functions span static and dynamic checks, source and deployed system, infrastructure,
  performance, availability, security, operability, domain-specific and temporal aspects.
- Approved design does not imply conformance: evidence is a separate versioned artifact.
- Minimal context in AGENTS.md, with links and an index rather than an all-document prompt.

## Architecture documentation review checklist
- [ ] Scope, critical stakeholders, goals and source references identified.
- [ ] All applicable quality characteristics considered; architecture drivers have measurable
      scenarios or an owned missing-information item.
- [ ] Context, structure, behavior, data, deployment, engineering and operational views are
      consistent; include relevant cross-cutting concepts and actual/target status.
- [ ] Architectural decisions have alternatives, trade-offs, approval/authority and links.
- [ ] Applicable constraints/QRs have measurable verification coverage or owned explicit gaps.
- [ ] Fitness functions are classified appropriately; validator, execution context, evidence,
      timing and escalation are defined. Every approved exception has scope and expiry.
- [ ] No unresolved IDs, orphaned records, stale authoritative claims or contradictory mandates
      are hidden. All examples and proposals are visibly distinguished from binding policy.
- [ ] Verification is documented accurately; unexecuted checks are not marked passed.
- [ ] Material changes have appropriate owner review. No secrets or sensitive data in docs.

Markdown and YAML metadata support automated indexing and validation, but do not enforce
semantic consistency by themselves. The accompanying architecture-review skill performs an AI-assisted review;
it is not a deterministic linter/graph validator. The governance skills propose and
implement project-specific checks on request; no universal executable governance
engine, configured platform integration or independent verifier is bundled.
