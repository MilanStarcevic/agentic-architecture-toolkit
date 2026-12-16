---
document: 06-building-blocks
status: draft
owner: TBD
last_reviewed: TBD
---

# Building-block, development and responsibility views

Show how the system is decomposed and how responsibilities, ownership and dependencies are constrained.

> Template: replace TBD and prompts with project evidence. Mark non-applicable sections N/A with a reason; disclose unknowns. Do not interpret instructional text as approved architecture.

## Hierarchy and structural model
Provide system/container/component or equivalent logical views at the necessary granularity.
Describe boundaries and allowed dependency directions; distinguish logical units, executable
services, libraries, packages and infrastructure resources. Do not imply each logical
component must be a separately deployed service.

## Building-block register
| BB ID | Name | Responsibility | Owner | Public interfaces | Dependencies | Data owned | Code/service location |
|---|---|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD |

Use [building block template](templates/building-block.md) for architectural units requiring detail.

## Modularity and ownership rules
Explicitly identify module/feature boundaries, permitted dependency patterns, violation conditions,
extension points, shared components, internal APIs, reuse and change impact.
Link relevant ADRs, quality goals, control IDs and applicable files or packages.

## Current versus target
Document as-built evidence (e.g. code revision, deployment inventory) separately from approved target
boundaries. Record architectural drift and migration gaps rather than silently redefining design.
