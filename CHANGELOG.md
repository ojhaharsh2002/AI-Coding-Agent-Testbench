# Changelog

Notable repository changes are recorded here. This changelog does not imply that planned evaluation tools or benchmark features have been implemented.

## 0.2.0 - 2026-12-21

- Added `run`, `list`, `summary` and `selftest` commands, a runner that executes a user-supplied agent command in a temporary workspace and scores it automatically, and a reference stand-in agent.
- Added acceptance tests for the nine remaining coding cases and keyword checks for the three explanation cases.
- Added checked-in reference solutions that verify every automated case passes and every starter fails.
- Added optional `protected_files` and `automated_checks` case fields with validation.

- Added 18 benchmark task specifications across six categories.
- Added selected runnable starter fixtures and acceptance tests for code-generation and debugging tasks.
- Added a dependency-free case metadata validator and evaluation JSON/CSV record utility.
- Hardened starter-file path checks and validation of persisted evaluation records.
- Added Python unit tests and CI checks for Markdown, case metadata, and the utility.

## 0.1.0 - Initial documentation and repository structure

- Added project overview, contribution guidance, policies, and governance documentation.
- Added evaluation, test-run, bug-report, and community-report templates.
- Added category guidance for proposed manual test cases.
- Added a Markdown lint workflow.
- No automated evaluation runner or agent performance results are included.
