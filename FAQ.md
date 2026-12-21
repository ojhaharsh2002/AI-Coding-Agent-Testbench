# Frequently asked questions

## What is this project?

It is a community testbench with curated task specifications, local metadata/scoring utilities, documentation, and contribution templates. It includes a command-line runner that can execute any command-line coding agent on the tasks and score the outcome with acceptance tests, but the runner has so far only been checked with a do-nothing agent and reference solutions, and no agent evaluation results have been published.

## Why compare coding agents?

Different agents may behave differently across tasks, models, environments, and prompts. Context-rich evaluations can help developers choose tools for particular needs without pretending that one tool is best for every situation.

## Is this affiliated with OpenAI or other AI companies?

No. This is an independent community project. It is not an official OpenAI project and is not affiliated with or endorsed by Anthropic, Google, GitHub, Cursor, or another provider.

## How can I contribute?

Read [Contributing](CONTRIBUTING.md), then propose a test case, documentation change, bug report, or evidence-based evaluation through the relevant issue template or a pull request.

## How are results calculated?

Reports may use the proposed 0–5 rubric in [Scoring system](docs/scoring-system.md), with N/A for inapplicable criteria. Scores must be accompanied by task context and evidence. No aggregate rankings or real scores have been published by this repository.

## Are results guaranteed to be objective?

No. The project seeks transparent and reproducible evidence, but human judgments, task selection, model changes, and other limitations affect results. Reports must disclose methodology, limitations, and subjective observations.

## Can I submit my own test cases?

Yes. Follow the [test case guidance](test-cases/README.md) and include an objective, initial state, instructions, expected behavior, and verification method.

## How are privacy and API keys handled?

Do not publish API keys, private repository code, confidential information, or personal data. Contributors are not required to expose any such information. See [Privacy and data handling](docs/privacy-and-data-handling.md).
