# Privacy and data handling

Protect credentials, personal information, and source material throughout evaluation, issue reporting, and review. Contributors are never required to publish confidential code or secrets.

## API keys and environment variables

- Do not put keys, access tokens, passwords, private keys, or credential-bearing URLs in prompts, commits, issues, reports, screenshots, or logs.
- Keep secrets in local environment variables or an approved secret manager. Do not commit local environment files.
- Before sharing logs or configuration, inspect them for secrets. Redact values without exposing enough context to reconstruct them.
- If a credential is exposed, revoke or rotate it promptly; deleting a visible copy does not remove it from repository history or caches.

## Private repositories and proprietary code

Only provide code to an AI service if you are authorized to do so and understand the provider's data handling terms. Do not publish private repository code or proprietary snippets in this project. Use a minimal synthetic example or a public sample when possible.

## Personal information and logs

Minimize personal data in test cases and evidence. Remove usernames, email addresses, local paths, access URLs, and unrelated identifiers from logs and screenshots where feasible. Do not upload data about another person without permission and a clear need.

## Sharing and retention

Assume that issue and pull-request content in a public repository is visible, copied, and retained by third parties. Submit only material you are permitted to share. Keep local raw logs only as long as needed, and avoid collecting irrelevant data.

## Reporting a privacy concern

Do not repeat sensitive content in a public report. Contact the repository owner privately through GitHub and identify the affected location without reproducing the secret or private data. Follow [Security](../SECURITY.md) for exposed credentials or security vulnerabilities.
