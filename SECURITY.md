# Security Policy

## Supported versions

Security corrections are applied to the current maintained release (`v1.2.0`) and the `main` branch. Older snapshots (`v1.1` and earlier) may not receive backports unless explicitly stated.

## Scope

This repository contains secure-software engineering guidance, templates, prompts, examples, schemas, and Python verification tooling. Valid security concerns include unsafe command examples, insecure defaults, misleading security claims, dependency or supply-chain guidance that introduces avoidable risk, prompt-injection weaknesses in recommended workflows, integrity-check bypasses, schema-validation gaps, or CI/workflow vulnerabilities.

## Private vulnerability reporting and disclosure

If a report contains sensitive exploit details, credentials, private data, or a technique unsafe to publish immediately, **do not include those details in a public issue**.

Report privately via GitHub Security Advisories:

- **Private Security Advisory:** [Report a vulnerability on GitHub](https://github.com/GannoK/GTS-Software-Assurance-Kit/security/advisories/new)
- **Published Advisories:** [GitHub Security Advisories](https://github.com/GannoK/GTS-Software-Assurance-Kit/security/advisories)

For non-sensitive documentation or security-guidance defects, open a standard issue at [GitHub Issues](https://github.com/GannoK/GTS-Software-Assurance-Kit/issues).

## Response and disclosure timelines

Best-effort target timelines for private vulnerability reports (solo-maintainer project; explicit workflow states track actual progress):

- **Acknowledgment:** within **72 hours** of report receipt.
- **Initial triage and severity assessment:** within **7 calendar days**.
- **Remediation and coordinated disclosure:** target **30 calendar days** for high/critical defects and **90 calendar days** for medium/low defects, coordinated with the reporter before public disclosure.

## What to include

Please provide enough detail to reproduce or evaluate the concern:

- affected file, workflow, or section;
- the unsafe or incorrect behavior;
- realistic impact and assumptions required for exploitation or harm;
- a safer alternative or patch, if known;
- references or evidence supporting the report.

## Handling states

Reports are tracked as `RECEIVED`, `TRIAGED`, `CONFIRMED`, `REMEDIATION_IN_PROGRESS`, `RESOLVED`, or `NOT_APPLICABLE`.

## Response philosophy

Security claims must be evidence-based. A proposed fix is not complete merely because it sounds safer; the behavior must be verified and covered by regression tests where practical. See [security/SECURITY_BOUNDARIES.md](security/SECURITY_BOUNDARIES.md) for the blast-radius matrix and consumer SLSA attestation verification instructions.
