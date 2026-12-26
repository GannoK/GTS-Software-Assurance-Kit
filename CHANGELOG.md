# Changelog

## v1.3.0 - 2026-12-26

- Completed the uniform **Apache-2.0** migration in prose: `LICENSE_DECISION.md`, `README.md`, `OPEN_THIS_FIRST.md`, `PUBLIC_RELEASE_READINESS.md`, `CONTRIBUTING.md`, `SECURITY.md`, and `security/SECURITY_BOUNDARIES.md` no longer describe a retired "dual" scheme or name `Apache-2.0` as both halves of one; the license history of `v1.1`, `v1.2.0`, and `v1.2.1` is recorded accurately.
- Repositioned the kit around its **PSI-Foundation / PSI-Architecture v0.1.1** grounding in `README.md` and `OPEN_THIS_FIRST.md`, mapping its profiles and control families to `gts.psi.blast_yield_classifier/v1.0`, `gts.psi.governed_harness_protocol/v1.0`, and `gts.psi.module_independence/v1.0`, alongside `ADR-SEC-0000`, `ADR-IP-0001`, `09_REFERENCE/05_STANDARDS_CROSSWALK.md`, and the sponsor link.
- Moved lockstep metadata to `1.3.0` / `2026-12-26` (`VERSION.txt`, `PACK_METADATA.json`, `CITATION.cff`), added `RELEASE_NOTES_v1.3.0.md`, and updated the `PACK_METADATA.json` audience to name engineers and assurance practitioners while keeping the kit beginner-usable.
- Replaced pasted GTS-AIRST tool names in `security/security_profile.yaml` and `security/SECURITY_BOUNDARIES.md` with the validators this repository actually ships, and corrected `primary_license_spdx` to a single `Apache-2.0`.
- Updated schema titles (`schemas/assurance.schema.json`, `schemas/security-control-evidence.schema.json`) and the reference-audit `User-Agent` to the current product name.
- Replaced "starter pack"/"starter kit" prose in the active guides with the product name (`GOVERNANCE.md`, `09_REFERENCE/02`, `09_REFERENCE/03`, `09_REFERENCE/05`, `10_CHATGPT_SETUP/00_READ_ME_FIRST.md`, `11_HANDBOOK/README.md`, `02_PROJECT_KNOWLEDGE_TEMPLATE/40_SECURITY.md`, `03_PROMPTS/06_SECURITY_REVIEW.txt`, `08_EXAMPLES/EXAMPLE_PROJECT_OVERVIEW.md`), and added `assurance profile`, `blast yield`, and `PSI-Foundation` to `09_REFERENCE/01_GLOSSARY.md`. Historical v1.1 artifacts keep their published titles.
- Upgraded hash-locked `ruff` from `0.16.6` to `0.17.8` with the 18 verified PyPI wheel hashes, held `mypy==1.20.2`, and added a Dependabot `ignore` range of `>= 2.4.0, < 2.6.0` for `mypy`.
- Regenerated the LF-normalized `MANIFEST_SHA256.txt`, and verified all 11 offline gates.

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
