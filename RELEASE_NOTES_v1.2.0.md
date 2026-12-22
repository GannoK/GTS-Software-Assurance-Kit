# GTS Software Assurance Kit v1.2.0

**Release Date:** 2026-12-22  
**Supersedes:** Dependabot PRs #18, #19, #20, #21, and #22

## Highlights

- **Least-Privilege CI/CD & Supply-Chain Hardening:** Moves all workflow write grants to job level (resolving Scorecard `TokenPermissionsID`), pins all actions to verified 40-char SHAs (`codeql-action` `v4.39.7`, `scorecard-action` `v2.6.0`, `upload-artifact` `v7.0.2`, `setup-python` `v7.1.0`), expands `CodeQL` to `python` + `actions`, preserves the required `verify` check while adding `verify-windows`, `lint-and-typecheck`, `workflow-security` (`zizmor` + `actionlint`), and `reuse-compliance`, and stages offline `.sigstore.json` attestation bundles.
- **Real Assurance & Schema Enforcement:** Closes Draft 2020-12 schemas (`schemas/assurance.schema.json` and `schemas/security-control-evidence.schema.json`) with hash-locked `jsonschema` validation, enforces manifest path-traversal/symlink/version bijection checks, blocks top-level write/`read-all`/`write-all` workflow permissions locally, normalizes cross-OS deterministic tar modes, and adds negative regression tests in `tests/test_ci_security_hardening.py`.
- **Security Policy & Governance (`ADR-SEC-0000` v1.1):** Adds private GitHub Security Advisory links and response timelines to `SECURITY.md` (resolving Scorecard `SecurityPolicyID`), plus `security/security_profile.yaml` and `security/SECURITY_BOUNDARIES.md`.
- **Dual Open Licensing (`Apache-2.0 AND CC-BY-4.0`):** Reconciles all root legal, attribution, citation, and readiness documentation with `REUSE.toml`, `NOTICE`, and `THIRD_PARTY_NOTICES.md`.

## Consumer Attestation Verification

```bash
gh attestation verify gts-software-assurance-kit-v1.2.0.tar.gz \
  --repo GannoK/GTS-Software-Assurance-Kit \
  --signer-workflow GannoK/GTS-Software-Assurance-Kit/.github/workflows/release-evidence.yml \
  --deny-self-hosted-runners
```

For air-gapped verification, validate against the companion `release-archive.sigstore.json` bundle.
