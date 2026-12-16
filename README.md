# AI-Native Architecture Documentation Framework

**A shared architectural knowledge base for humans and AI agents — from requirements and design decisions to executable architectural governance.**

A technology-, domain- and CI/CD-agnostic repository template for architects and
engineering teams using AI-assisted software delivery. It makes architectural intent
explicit, keeps decisions traceable, and helps teams translate quality requirements into
measurable fitness functions.

Version **1.2** · [MIT License](LICENSE)

## Why this framework?

AI agents can implement entire features quickly, but they need more than a system diagram
or a collection of prompts. They need the architectural context, rationale, quality
targets, constraints and boundaries that guide implementation.

This framework brings those together in version-controlled Markdown, with:

- **Comprehensive architecture documentation** — stakeholder concerns, requirements,
  quality scenarios, architecture views, decisions, risks and operations.
- **Human and AI readability** — stable identifiers, structured metadata, links,
  ownership and explicit approval status.
- **AI-assisted architecture workflows** — six repository-local Claude Code skills
  that help an architect discover, design, decide, review and govern architecture.
- **Executable governance** — a method for proposing, implementing and validating
  fitness functions across the application, infrastructure and operational environment.
- **Progressive context retrieval** — agents load the relevant records rather than
  the whole documentation tree for every task.

The framework is an original synthesis of established architecture approaches,
not an official arc42 extension or a certification against any ISO standard.

## Getting started

**For a new project:** obtain a copy of this template repository (clone it or extract
the archive into a clean project directory). If the repository is configured as a
GitHub template, you can also create your own repository from it.

**For an existing project:** merge the architecture documentation, `.claude/skills/`,
`AGENTS.md` and `CLAUDE.md` into your repository. Do not overwrite existing
architecture records, instructions, same-named skills or project configuration.

### Using Claude Code

1. Put approved project requirements, workshop notes and architectural constraints
   (or authorized source references) into `docs/input/`.
2. Open Claude Code from your project root:

   ```bash
   claude
   ```

3. Check the loaded project instructions with `/memory` and the project skills with
   `/skills`.
4. Start discovery:

   ```text
   /architecture-discovery docs/input/
   ```

5. Answer the questions, inspect the Markdown changes and approve the architectural
   intent before moving to design.

Claude Code is optional for the documentation framework itself. Other AI coding
agents can use the same architecture index, record conventions, templates and
[AGENTS.md](AGENTS.md); their skill installation mechanisms may differ.
Claude Code must be available to invoke the supplied slash commands.

## Architecture workflow

```mermaid
flowchart TD
    I["Project inputs and architect context"] --> A["Architecture discovery"]
    A --> B["Architecture design and trade-offs"]
    B --> C{"Human decision"}
    C -->|Revise| B
    C -->|Approve| D["Record ADR and update architecture"]
    D --> E["Design fitness functions"]
    E --> F{"Human approval"}
    F -->|Revise| E
    F -->|Authorize| G["Implement and validate controls"]
    G --> H["Architecture review and evidence"]
    H -->|New driver or drift| A
    G --> J["Separate approval for activation"]
```

| Claude Code skill | Purpose |
|---|---|
| [`/architecture-discovery`](.claude/skills/architecture-discovery/SKILL.md) | Extract drivers, clarify gaps and interview the architect. |
| [`/architecture-design`](.claude/skills/architecture-design/SKILL.md) | Compare options and propose candidate architecture and ADRs. |
| [`/architecture-decision`](.claude/skills/architecture-decision/SKILL.md) | Record explicit human decisions and update affected artifacts. |
| [`/architecture-review`](.claude/skills/architecture-review/SKILL.md) | Review completeness, consistency, drift and governance coverage. |
| [`/fitness-function-design`](.claude/skills/fitness-function-design/SKILL.md) | Specify appropriate verification across all relevant quality characteristics. |
| [`/fitness-function-implementation`](.claude/skills/fitness-function-implementation/SKILL.md) | Implement approved controls, validate them and capture evidence. |

All six skills are explicitly human-invoked. They do not approve decisions,
thresholds, verifier activation or deployments on behalf of the architect.

For an end-to-end worked workflow with example commands and approval checkpoints,
see the [Claude Code workflow guide](docs/architecture/17-claude-workflow.md).

## Documentation structure

Start with the [architecture index](docs/architecture/README.md). Complete the
relevant sections incrementally; mark non-applicable areas and identify unresolved
information rather than filling templates for their own sake.

| Section | Architectural information |
|---|---|
| [00 — Conventions](docs/architecture/00-conventions.md) | Knowledge model, identifiers, relationships, lifecycle and provenance |
| [01 — Purpose and scope](docs/architecture/01-purpose-and-scope.md) | Stakeholders, goals and boundaries |
| [02 — Drivers and constraints](docs/architecture/02-drivers-and-constraints.md) | Architecturally significant requirements, constraints and principles |
| [03 — Quality attributes](docs/architecture/03-quality-attributes.md) | Quality priorities and measurable scenarios |
| [04 — Solution strategy](docs/architecture/04-solution-strategy.md) | Major architectural choices and trade-offs |
| [05 — Context and interfaces](docs/architecture/05-context-and-interfaces.md) | External boundaries, dependencies and contracts |
| [06 — Building blocks](docs/architecture/06-building-blocks.md) | Responsibilities, structure and dependencies |
| [07 — Runtime behavior](docs/architecture/07-runtime-behavior.md) | Interaction scenarios, concurrency and failures |
| [08 — Data and information](docs/architecture/08-data-and-information.md) | Data ownership, lifecycle, classification and flows |
| [09 — Deployment and infrastructure](docs/architecture/09-deployment-infrastructure.md) | Runtime topology, platform and environments |
| [10 — Cross-cutting concepts](docs/architecture/10-crosscutting-concepts.md) | Recurring patterns and system-wide design rules |
| [11 — Development and delivery](docs/architecture/11-development-delivery.md) | Engineering practices, testing and delivery |
| [12 — Operations and support](docs/architecture/12-operations-support.md) | Observability, reliability, recovery and support |
| [13 — Architecture decisions](docs/architecture/13-decisions.md) | Decisions, rationale, status and traceability |
| [14 — Governance](docs/architecture/14-governance.md) | Fitness functions, controls and evidence |
| [15 — Risks and evolution](docs/architecture/15-risks-evolution.md) | Risks, assumptions, debt, exceptions and migration |
| [16 — Glossary](docs/architecture/16-glossary.md) | Shared business and technical terminology |

The [record templates](docs/architecture/templates/README.md) include quality scenarios,
ADRs, fitness functions, building blocks, interfaces, runtime scenarios, evidence and
exceptions. The [worked example](docs/architecture/examples/01-capacity-and-recovery.md)
illustrates traceability for capacity and recovery.

## How architecture becomes actionable

```mermaid
flowchart LR
    A["Goals and stakeholder concerns"] --> B["ASRs / constraints / quality scenarios"]
    B --> C["Architecture decisions"]
    C --> D["Architecture views and implementation"]
    B --> E["Fitness functions"]
    C --> E
    D --> F["Actual system evidence"]
    E --> F
    F --> G["Review and evolution"]
```

A shared documentation model with stable IDs and explicit relations supports both
human navigation and AI impact analysis. An architectural decision is not the same
as evidence of conformance; a documented fitness function is not an implemented control.

The governance approach includes, where applicable:

| Quality concern | Example verification mechanism |
|---|---|
| Performance and capacity | Load tests and conditional latency/capacity objectives |
| Reliability and resilience | Controlled fault experiments, restore exercises and monitoring |
| Security and privacy | Authorization tests, policy-as-code and audit evidence |
| Compatibility | API/event schema and integration checks |
| Maintainability | Dependency and coupling analysis |
| Operability | SLOs, telemetry, runbook and recovery validation |
| Cost and evolution | Cost-per-transaction metrics, time-dependent debt thresholds |

Choose mechanisms to match the project and the full set of governing requirements.
Executable verifiers belong in the project's existing testing, infrastructure,
monitoring and delivery tooling. No CI/CD platform or cloud provider is required.

## Repository layout

```text
.
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── .claude/skills/               # Six independently invoked workflows
├── docs/
│   ├── input/                    # Project input guidance
│   └── architecture/
│       ├── README.md             # Architecture index
│       ├── 00-...md to 16-...md  # Architecture documentation sections
│       ├── 17-claude-workflow.md # Practical usage guide
│       ├── 99-foundations.md     # References and coverage mapping
│       ├── templates/            # Reusable record templates
│       └── examples/             # Fictional example
├── scripts/                      # Optional standalone template validation
└── .github/                      # GitHub issue/PR templates and ownership guidance
```

Instantiate `quality-scenarios/`, `decisions/`, `fitness-functions/` and
`evidence/` beneath the architecture directory as records are created. Adapt
placement to your project's existing conventions if necessary.

## Validate the template

A standalone validation utility checks the framework's expected files, YAML
frontmatter, the six project skills and relative Markdown file links. It has
no CI/CD integration, external service or Claude API dependency.

With Python 3.10+:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r scripts/requirements.txt
python scripts/validate_template.py
python -m unittest discover -s scripts/tests -v
```

Windows users can activate the environment with `.venv\Scripts\activate`
in Command Prompt, or use the environment's Python executable directly.

Run these same commands in any CI/CD system if you choose. The utility checks
structural consistency only: it does not run Claude, verify semantic architecture
consistency, implement project fitness functions or establish system compliance.

## Foundations

The framework combines the complementary strengths of:

- arc42 — practical architecture documentation
- ISO/IEC/IEEE 42010 — architecture description concepts and relationships
- SEI Views and Beyond — documentation of architectural views and cross-view concerns
- Rozanski & Woods — viewpoints and quality perspectives
- Simon Brown's Software Guidebook — developer-oriented documentation
- ISO/IEC 25010 — product quality characteristics
- MADR — Markdown architecture decision records
- Building Evolutionary Architectures — fitness functions and continuous governance

See the [foundation references and coverage mapping](docs/architecture/99-foundations.md)
for the complete links and the mapping to arc42.

## Scope and limitations

The template is a starting point for architectural work. It is not a certified
architecture standard, a deployed governance platform, or a substitute for authorized
decisions, independent verification and engineering judgment. AI workflows are
instructions, not enforced access controls; use your own tool permissions, review,
protected artifacts and appropriate execution environments.

## Contributing and license

Contributions to the framework, examples and skills are welcome. See
[CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md),
[SECURITY.md](SECURITY.md) and [CHANGELOG.md](CHANGELOG.md).

Released under the [MIT License](LICENSE).
