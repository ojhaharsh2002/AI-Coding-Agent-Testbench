# Project overview

## Purpose

AI-Coding-Agent-Testbench is a community framework for documenting how AI coding agents behave on bounded software tasks. It emphasizes repeatable procedures, evidence, and careful interpretation rather than a universal leaderboard.

## Scope

The repository defines evaluation guidance, criteria, scoring conventions, report formats, and category descriptions. Evaluations may cover code generation, debugging, refactoring, code explanation, instruction following, and edge cases.

At present, the project provides a local command-line runner and executable acceptance tests for 15 of its 18 cases. It does not provide built-in integrations for specific agents, a hosted results service, or published agent evaluations. Automatic scoring covers functional correctness and instruction adherence only; all other judgments remain human. Any future tooling should be clearly distinguished from this current scope.

## Intended audience

The project is intended for developers choosing or studying coding agents, researchers designing task-based comparisons, and contributors interested in documenting reproducible software tasks. Participants should be able to understand the methodology without needing specialized benchmark infrastructure.

## Evaluation architecture

An evaluation has four related parts:

1. **Test case:** an objective, starting state, task instructions, expected behavior, and verification plan.
2. **Run record:** the exact agent/model, versions, environment, prompt, configuration, outputs, and execution notes.
3. **Assessment:** evidence-based verification plus criterion-level scores or N/A decisions.
4. **Report:** a contextual summary that identifies limitations and separates observations from interpretation.

The templates in [`../evaluations/`](../evaluations/README.md) support these records. Category guidance under [`../test-cases/`](../test-cases/README.md) describes the kinds of tasks that may be proposed.

## Long-term vision

The long-term goal is a transparent, versioned collection of community-maintained tasks and reports that can be independently reproduced and responsibly compared. Tools for automation or visualization are future possibilities, not current project capabilities. Any growth should preserve privacy, maintainability, and methodological clarity.
