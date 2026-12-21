# Roadmap

This roadmap describes possible future work, not completed features. Priorities may change as maintainers and contributors learn what is useful. Proposals and discussion are welcome through GitHub issues.

## Documentation improvements

- Planned: refine the getting-started path based on contributor feedback.
- Planned: add examples for documenting task setup, evidence, and limitations.
- Planned: review terminology and accessibility as the project grows.

## Test case expansion

- Completed: publish an initial set of 18 task specifications (three per category).
- Completed: add runnable starter fixtures and acceptance tests for all 15 coding cases (keyword checks for the 3 explanation cases).
- Planned: define guidance for versioning cases and preserving their initial state.
- Planned: include cases that test safety, uncertainty, and clarification behavior where appropriate.

## Automated evaluation tools

- Completed: add dependency-free test-case metadata validation and local JSON/CSV evaluation record commands.
- Completed: a local runner (`run`, `selftest`, `list`, `summary`) that launches a user-supplied agent command, applies acceptance tests and scope checks, and records automatic scores. It needs no credentials of its own.
- Planned: run it against real agents and publish the first evidence-backed reports.
- Planned: sandboxed execution (container) for untrusted agents.
- Planned: investigate report-completeness validation.
- No built-in integrations for specific agents are implemented; the runner takes a command template.

## Result visualization

- Planned: explore ways to present contextual results without reducing them to unsupported universal rankings.
- Planned: define data formats and provenance requirements before publishing aggregate views.

## Community participation

- Planned: develop a transparent maintainer and review process as participation grows.
- Planned: make it easier for contributors to propose cases and challenge unclear conclusions.

## Reproducibility improvements

- Planned: publish versioned case bundles and environment manifests when there is a concrete suite to reproduce.
- Planned: define repeat-run guidance and assess how to report variability.
