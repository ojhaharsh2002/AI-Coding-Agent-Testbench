# Security policy

## Reporting a vulnerability

Do not disclose a suspected vulnerability in a public issue, pull request, or discussion. Use GitHub's private vulnerability reporting feature for this repository if it is enabled. If it is unavailable, contact the repository owner privately through GitHub. No security email address is designated by this project.

Include a concise description, affected files or components, potential impact, and reproduction details that do not expose secrets or other people's data. Do not attach live credentials, private source code, or sensitive personal information.

## Responsible disclosure

Give maintainers a reasonable opportunity to investigate and coordinate a fix before public disclosure. Please avoid accessing, modifying, or disrupting systems or data that are not yours while investigating. Maintainers will acknowledge reports when practical, assess scope and severity, and coordinate updates; no response-time guarantee is currently established.

## Sensitive information

Never put API keys, passwords, access tokens, private keys, private repository code, or confidential logs in a public report. If a credential was exposed, revoke or rotate it immediately and notify its owner. Removing a secret from the latest commit does not erase it from repository history or copies.

## Security review practices

Changes should be reviewed for accidental secrets, unsafe workflow permissions, untrusted input handling, and unnecessary dependencies. CI should use least-privilege permissions and trusted, maintained actions. This guidance describes intended practices; it is not a claim that a formal security audit has occurred.
