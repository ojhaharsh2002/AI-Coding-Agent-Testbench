# Contributing

Thank you for helping make coding-agent evaluations more useful and reproducible. Contributions can improve test cases, methodology, documentation, templates, or reports. Contributions should be respectful, evidence-based, safe to share, and clear about uncertainty.

## Before you begin

- Read the [Code of Conduct](CODE_OF_CONDUCT.md), [testing methodology](docs/testing-methodology.md), and [privacy guidance](docs/privacy-and-data-handling.md).
- Check existing issues and test cases to avoid duplication.
- You need Git and a GitHub account for the usual fork-and-pull-request workflow. Markdown editing requires no special development environment.
- Python 3.10 or later is needed to validate task metadata and run the utility tests.
- Do not include API keys, private repository content, personal data, or other confidential material.

## Set up the repository

```sh
git clone https://github.com/ojhaharsh2002/AI-Coding-Agent-Testbench.git
cd AI-Coding-Agent-Testbench
git switch -c docs/describe-your-change
```

For contributions from a fork, clone your fork and add the project repository as `upstream` if needed. Keep your branch focused and based on the current default branch.

## Branch and commit conventions

Use short, descriptive branch names with a category prefix, for example `docs/scoring-guidance`, `test-case/input-validation`, or `fix/broken-link`. Use clear commit subjects in the imperative mood, such as `Add debugging case guidance` or `Clarify missing-score handling`. No strict commit-message parser is currently required.

## Add a test case

1. Choose a category under [`test-cases/`](test-cases/README.md), or explain why a new category is needed.
2. Add a JSON definition under the matching category directory. Follow the existing cases and include `id`, `title`, `category`, `difficulty`, `problem_statement`, `instructions`, `starter_files`, `expected_behavior`, `acceptance_criteria`, `evaluation_checklist`, and `reproduction_instructions`.
3. Ensure the case is safe to distribute and does not rely on confidential code, credentials, or inaccessible services.
4. Include expected failure patterns only when they are hypotheses or observations, and label them accordingly.
5. Submit a proposal using the [test case issue template](.github/ISSUE_TEMPLATE/test-case-proposal.md) or include the case in a pull request.

Run `python scripts/testbench.py validate` to check all cases for required fields, valid values, and duplicate IDs. If your change affects the Python utility, run `python -m unittest discover -s tests -v`.

## Report bugs and evaluation results

Use the [bug report guidance](bug-reports/README.md) for agent defects, instruction failures, reproducibility problems, documentation issues, and infrastructure problems. For evaluations, complete the [evaluation template](evaluations/evaluation-template.md) and follow [report requirements](reports/README.md). Include evidence that can be shared publicly and identify observations versus interpretations.

## Documentation contributions

Use descriptive headings, concise language, relative links for repository pages, and consistent terminology. State whether a feature is implemented, proposed, or planned. Do not make claims about agent performance without evidence. If a detail is unknown, identify it as unknown rather than guessing.

## Pull request requirements

Before opening a pull request:

- Keep changes focused and explain the motivation.
- Update related documentation and links.
- Review the rendered Markdown and check that relative links resolve.
- For evaluation changes, confirm that methods, inputs, and evidence are included or explain what is unavailable.
- Confirm that no secrets, confidential source, personal information, or unlicensed material is included.
- Complete the [pull request template](.github/PULL_REQUEST_TEMPLATE.md).

The repository workflow checks Markdown formatting, benchmark metadata, and Python unit tests on pushes and pull requests. Passing checks do not validate factual claims or evaluation evidence.

## Review expectations

Reviewers may ask for clearer scope, reproducibility details, privacy safeguards, or a more precise distinction between observations and conclusions. Review is based on usefulness, evidence, clarity, safety, and alignment with project policy. Evaluations of a tool are not endorsements. Contributors are expected to engage constructively and follow the [Code of Conduct](CODE_OF_CONDUCT.md).
