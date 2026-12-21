# AI-Coding-Agent-Testbench

An open-source community testbench for evaluating AI coding agents through reproducible task-focused software work, structured testing, debugging scenarios, and transparent performance reports.

This project helps developers understand how coding agents behave on specific tasks. It does not claim that one tool is universally better than another. Results are useful only in the context of their task, setup, date, and evidence.

> **Project status:** The repository contains 18 curated task specifications and local metadata/scoring utilities. It does not execute coding agents, and no agent evaluation results have been published.

## Contents

- [Mission](#mission)
- [Why this project exists](#why-this-project-exists)
- [Supported agents](#supported-agents)
- [Test categories](#test-categories)
- [How evaluations work](#how-evaluations-work)
- [Evaluation criteria](#evaluation-criteria)
- [Quick start](#quick-start)
- [Validate and record evaluations](#validate-and-record-evaluations)
- [Contributing test cases](#contributing-test-cases)
- [Submitting evaluation reports](#submitting-evaluation-reports)
- [Repository structure](#repository-structure)
- [Transparency and reproducibility](#transparency-and-reproducibility)
- [Project status and roadmap](#project-status-and-roadmap)
- [License](#license)

## Mission

We provide a community-maintained framework for testing, documenting, and comparing AI-powered coding agents. Evaluations should be repeatable, evidence-based, clear about uncertainty, and independent of vendor claims.

The project aims to help people assess code generation, debugging, codebase understanding, refactoring, instruction following, handling of incomplete requirements, maintainability, and consistency across repeated runs.

## Why this project exists

Agent capabilities vary by task, model and tool version, prompt, context, repository, and environment. A single ranking can hide those differences. This testbench favors documented test cases and contextual reports over broad claims. It also gives contributors a shared format for recording what was tried, what happened, and how the outcome was checked.

## Supported agents

The project is designed to accept reports about tools such as OpenAI Codex, Claude Code, Gemini CLI, Cursor, GitHub Copilot, and other compatible coding agents. Mentioning a tool here indicates documentation compatibility only; it does not mean that the tool has been evaluated. See [supported agents](docs/supported-agents.md) for the distinction between compatibility and evidence.

This is an independent community project, not an official project or endorsement of OpenAI, Anthropic, Google, GitHub, or any other provider.

## Test categories

| Category | What it examines |
| --- | --- |
| [Code generation](test-cases/code-generation/README.md) | Building functional, readable code from requirements |
| [Debugging](test-cases/debugging/README.md) | Finding root causes and verifying fixes |
| [Refactoring](test-cases/refactoring/README.md) | Improving structure without changing behavior |
| [Code explanation](test-cases/code-explanation/README.md) | Understanding unfamiliar code and execution flow |
| [Instruction following](test-cases/instruction-following/README.md) | Respecting constraints, conventions, and repository guidance |
| [Edge cases](test-cases/edge-cases/README.md) | Handling ambiguity, invalid input, boundaries, and missing dependencies |

## How evaluations work

1. Select or propose a test case with a clear objective, repository state, instructions, and expected outcome.
2. Record the agent and model versions, environment, exact prompt, configuration, and any relevant constraints.
3. Run the task in a documented state. For comparisons, keep conditions as similar as practical and disclose unavoidable differences.
4. Verify outcomes with tests, review, or other specified evidence. Separate observed facts from evaluator judgment.
5. Record results with the [evaluation template](evaluations/evaluation-template.md) and, when useful, the [test-run template](evaluations/test-run-template.md).
6. Submit a report for review. Reports are not official findings until accepted and merged; acceptance does not imply vendor endorsement.

Agent runs remain manual: the utilities validate case metadata and manage human-entered evaluation records, but do not launch agents or judge their output. Read the [testing methodology](docs/testing-methodology.md) and [reproducibility guide](docs/reproducibility.md) before comparing results.

## Evaluation criteria

The proposed criteria are functional correctness, instruction adherence, code quality, debugging accuracy, maintainability, test coverage, efficiency, and error handling. Criteria may be marked N/A when they do not apply. Definitions and practical examples are in [evaluation criteria](docs/evaluation-criteria.md); the score guide is in [scoring system](docs/scoring-system.md).

## Quick start

1. Clone the repository: `git clone https://github.com/ojhaharsh2002/AI-Coding-Agent-Testbench.git`
2. Read [Getting started](docs/getting-started.md) and select a category under [`test-cases/`](test-cases/README.md).
3. Perform a manual run using a test case's recorded instructions. Do not send secrets or private code to an agent or publish them in this repository.
4. Record the conditions, output, and verification evidence using the templates in [`evaluations/`](evaluations/README.md).
5. Submit a pull request or use the appropriate [issue template](.github/ISSUE_TEMPLATE/).

Agent execution and output verification are manual. The included CLI checks task definitions and can store scores and export review data; it does not run an agent.

## Validate and record evaluations

Python 3.10 or later is required; the utilities use only the standard library.

```sh
python scripts/testbench.py validate
python -m unittest discover -s tests -v
```

Record a human-reviewed run against one of the case IDs in JSON. Replace the example values with observations from a completed run; this command is not an evaluation result. Scores are optional: leave unassessed criteria out, and use `N/A` only when a criterion does not apply, explaining why in the notes.

```sh
python scripts/testbench.py record \
  --evaluation-id eval-example-001 \
  --case-id implement-ascii-slug \
  --agent "Agent name and version" \
  --model "Model name or unknown" \
  --score functional_correctness=4 \
  --score instruction_adherence=5 \
  --notes "Describe the evidence and any limitations." \
  --output evaluations/records.json
python scripts/testbench.py export --input evaluations/records.json --format csv
```

Use the real run date and observed agent/model identifiers. `evaluations/records.json` is local evaluation data and should only be committed when its contents are safe and authorized to publish. The CLI does not calculate aggregate rankings.

## Contributing test cases

Start with [Contributing](CONTRIBUTING.md) and [test case guidance](test-cases/README.md). A useful case is scoped, safe to share, has an explicit initial state and expected behavior, and includes a practical verification method. Submit proposals with the [test case issue template](.github/ISSUE_TEMPLATE/test-case-proposal.md), or open a pull request with the test case and documentation.

## Submitting evaluation reports

Use the [evaluation submission issue template](.github/ISSUE_TEMPLATE/evaluation-submission.md) to propose a report, and include completed evaluation records and supporting evidence in a pull request. Never publish credentials, confidential source, personal data, or provider data you are not allowed to share. See [privacy and data handling](docs/privacy-and-data-handling.md).

## Repository structure

- `docs/` — project guidance, methodology, criteria, and reference material.
- `test-cases/` — category-specific guidance for community test cases.
- `test-cases/<category>/*.json` — 18 validated benchmark task specifications.
- `test-cases/code-generation/fixtures/` and `test-cases/debugging/fixtures/` — selected runnable starters and acceptance tests.
- `evaluations/` — report formats, an explicitly fictional example, and local score records.
- `scripts/testbench.py` — standard-library validator and evaluation record/export CLI.
- `tests/` — automated unit tests for the utility.
- `bug-reports/` — guidance for reporting agent or testbench problems.
- `reports/` — requirements and format for community reports.
- `.github/` — contribution templates and Markdown checks.
- Root files — project policies, governance, support, and citation metadata.

## Transparency and reproducibility

No results, rankings, test counts, or execution claims are published without supporting evidence. Reports must identify the tested agent and version, model where known, exact prompt, environment, verification method, and limitations. Distinguish measured facts from subjective observations, disclose missing information, and avoid comparing incompatible tasks. See [methodology](docs/testing-methodology.md), [reproducibility](docs/reproducibility.md), and [limitations](docs/limitations.md).

## Project status and roadmap

The repository provides 18 task specifications, metadata validation, local score recording/export, documentation, templates, policies, and CI checks. The tasks are not run automatically, there are no agent integrations or result database, and no agent evaluation findings have been published. Planned work is tracked in the [roadmap](ROADMAP.md); planned items are not implemented features.

## License

This project is distributed under the [MIT License](LICENSE).
