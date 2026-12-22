# Changelog

## v1.2.1 - 2026-12-22

- Switched the entire repository to a uniform **Apache-2.0** open-source license (`LICENSE`, `REUSE.toml`, `NOTICE`, `PACK_METADATA.json`, `CITATION.cff`, and documentation; removed `LICENSES/CC-BY-4.0.txt`).

## v1.2.0 - 2026-12-22

- Reconciled dual open licensing (`Apache-2.0` for executable code, schemas, workflows, and JSON templates; `CC-BY-4.0` for documentation, guides, prompts, and handbooks) across `LICENSE`, `NOTICE`, `REUSE.toml`, `LICENSE_DECISION.md`, `ATTRIBUTION.md`, `CONTRIBUTING.md`, `CITATION.cff`, `THIRD_PARTY_NOTICES.md`, `PUBLIC_RELEASE_READINESS.md`, `OPEN_THIS_FIRST.md`, and `README.md`.
- Upgraded `SECURITY.md` with private GitHub Security Advisory reporting links and target acknowledgment/triage timelines (addressing Scorecard `SecurityPolicyID`).
- Hardened all 5 GitHub Actions workflows with top-level `permissions: contents: read`, job-scoped write permissions (addressing Scorecard `TokenPermissionsID`), current pinned 40-char SHAs (superseding Dependabot PRs #18–#22), `CodeQL` `python` + `actions` matrix, `verify-windows` + `.gitattributes` LF normalization, cache-isolated `ruff` + `mypy`, `zizmor --offline --strict-collection .` + `actionlint`, `fsfe/reuse-action`, Dependabot `pip` + 7-day cooldowns, and offline `.sigstore.json` bundle staging.
- Closed Draft 2020-12 JSON Schemas (`schemas/assurance.schema.json`, `schemas/security-control-evidence.schema.json`), wired hash-locked `jsonschema` validation and top-level write-permission detection into `tools/assurance_audit.py`, hardened manifest traversal/symlink/version checks in `tools/verify_repository.py`, normalized cross-OS tar permissions in `tools/build_release_evidence.py`, resolved all `ruff`/`mypy` findings, and added `tests/test_ci_security_hardening.py`.
- Added `ADR-SEC-0000` v1.1 governance artifacts (`security/security_profile.yaml`, `security/SECURITY_BOUNDARIES.md`) and `RELEASE_NOTES_v1.2.0.md`.

## Repository publication - 2026-09-07

- Published the v1.1 pack under the broader **GTS Software Assurance Kit** repository identity.
- Selected CC BY 4.0 for original authored content and added attribution guidance.
- Added contribution, conduct, and security policies.
- Added GitHub issue/PR templates and a repository verification workflow.
- Preserved the historical v1.1 handbook and visual artifact naming for provenance.

## v1.1 - 2026-09-06

- Added a one-page visual quick start.
- Added a printable beginner handbook in DOCX and PDF.
- Added STARTER, PRODUCTION, and HIGH ASSURANCE profiles.
- Added current ChatGPT-specific setup instructions alongside vendor-neutral guidance.
- Added a fully completed example project knowledge pack.
- Added a public-release-readiness file.
- Expanded beginner guidance for choosing an appropriate assurance level.
- Updated package metadata and integrity manifest.

## v1.0 - 2026-09-05

Initial release:
- beginner onboarding and AI-assistant setup;
- project knowledge/RAG template;
- reusable global and project prompts;
- bounded software lifecycle;
- evidence/change-control model;
- secure software baseline;
- threat-model guide;
- AI/RAG security guidance;
- dependency/SBOM/supply-chain guidance;
- security testing layers;
- production gates;
- templates;
- release and incident checklists;
- worked example;
- standards reference.
