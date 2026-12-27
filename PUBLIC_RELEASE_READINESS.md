# GTS Software Assurance Kit — Public release readiness - v1.3.0

Status: **READY FOR PUBLICATION**

## Completed

- [x] beginner quick-start workflow;
- [x] vendor-neutral RAG-first project template;
- [x] secure-development workflow;
- [x] STARTER / PRODUCTION / HIGH ASSURANCE profiles;
- [x] current ChatGPT-specific setup guide;
- [x] complete worked project knowledge example;
- [x] printable handbook and one-page visual quick start;
- [x] PSI-Foundation / PSI-Architecture v0.1.1 grounding recorded in `README.md` and `OPEN_THIS_FIRST.md`, mapping the assurance profiles and control families to `gts.psi.blast_yield_classifier/v1.0`, `gts.psi.governed_harness_protocol/v1.0`, and `gts.psi.module_independence/v1.0`;
- [x] single open license (`Apache-2.0`) verified via REUSE 3.3 across code, schemas, and docs, with `NOTICE`, `THIRD_PARTY_NOTICES.md`, and the per-release record in `LICENSE_DECISION.md`;
- [x] `SECURITY.md` upgraded with private GitHub Security Advisory link and response timelines;
- [x] `ADR-SEC-0000` v1.1 security profile (`security/security_profile.yaml`, `security/SECURITY_BOUNDARIES.md`) naming the validators this repository actually ships;
- [x] closed Draft 2020-12 JSON Schemas enforced with hash-locked `jsonschema` validation;
- [x] cross-OS CI verification (`verify`, `verify-windows`, `lint-and-typecheck`, `workflow-security`, `reuse-compliance`, `CodeQL` `python` + `actions`);
- [x] deterministic release evidence with SLSA v1 provenance attestation and offline `.sigstore.json` staging;
- [x] lint toolchain hash-locked at `ruff==0.17.8`, with `mypy==1.20.2` held and Dependabot set to ignore `>= 2.4.0, < 2.6.0`;
- [x] release metadata in lockstep at `1.3.0` / `2026-12-26` (`VERSION.txt`, `PACK_METADATA.json`, `CITATION.cff`, `RELEASE_NOTES_v1.3.0.md`);
- [x] integrity manifest regenerated with LF normalization.

## Publication identity

- Repository: `GannoK/GTS-Software-Assurance-Kit`
- Release: `v1.3.0`
- License: `Apache-2.0`
- Creator attribution: `Kyle Gannon (GannoK)`
- Framework grounding: `PSI-Foundation / PSI-Architecture v0.1.1`

The historical v1.1 handbook and visual artifacts retain their original **Secure AI Software Starter Pack** naming to preserve release provenance. The repository name is the broader project identity.
