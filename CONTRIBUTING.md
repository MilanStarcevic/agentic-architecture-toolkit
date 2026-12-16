# Contributing

This project develops a reusable architecture documentation framework and AI-assisted
architecture workflows. Contributions should serve both human architects and AI agents,
without prescribing technologies, cloud providers or CI/CD platforms.

## What makes a useful contribution?

- Better architectural coverage, clarity, structure or artifact traceability.
- Improved skill instructions, especially on realistic architecture tasks.
- A reproducible example of a quality scenario, decision or governance mechanism.
- Corrections to factual references or inconsistencies across templates.
- Improvements to the standalone validation and its tests.

For substantial changes, open an issue describing the problem and proposed trade-off
before implementing it. A change to a core architectural convention should explain
the rationale, impact on existing users, alternatives and compatibility.

## Working on a change

1. Fork or clone the repository and create a focused branch.
2. Make the smallest coherent change; update related index entries, record templates,
   skill references, examples and release notes when affected.
3. Keep Markdown readable, headings consistent, IDs stable and links relative.
4. Preserve separation of approved intent, proposals and observed evidence.
5. Keep Claude skills concise. Do not introduce automatic approvals, blanket access,
   arbitrary code execution or deployment permissions.
6. Run the standalone validation and its tests. If changing a skill's behavior, also
   exercise it on a disposable synthetic project when possible and report actual results.
7. Open a pull request explaining the change, its rationale, affected paths, validation
   evidence and limitations. Link an existing issue when applicable.

Use the [documentation conventions](docs/architecture/00-conventions.md) as the
reference for new record types and relationships. The [Claude workflow guide](docs/architecture/17-claude-workflow.md)
also includes a skill-behavior smoke-test checklist.

## Local structural validation

Requires Python 3.10+ and the optional validator dependency:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r scripts/requirements.txt
python scripts/validate_template.py
python -m unittest discover -s scripts/tests -v
```

No particular CI/CD service is assumed or configured. The structural checks are useful
but not evidence that an AI workflow or an architectural control works in a real project.

## AI-assisted contributions and privacy

AI-assisted contributions are welcome when a contributor reviews them and takes
responsibility for their correctness, provenance and any licensing obligations.
Clearly describe any behavior you could not test. Do not commit production credentials,
private client content, personal data, sensitive logs or proprietary source material.
Use synthetic or properly authorized examples and cite external sources.

Do not reproduce licensed standards or third-party asset content without permission.
By submitting a contribution, ensure you have permission to license it under the
project's [MIT License](LICENSE). See the [code of conduct](CODE_OF_CONDUCT.md)
and [security policy](SECURITY.md).
