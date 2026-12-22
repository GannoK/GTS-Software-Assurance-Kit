# GTS Software Assurance Kit v1.2.1

**Release Date:** 2026-12-22  
**Supersedes:** `v1.2.0` dual-license split (and closed PR #2)

## Highlights

- **Uniform Apache-2.0 Open-Source Licensing:** Applies `Apache-2.0` uniformly across all code, schemas, CI workflows, templates, guides, and handbooks (`REUSE.toml`, `LICENSE`, `NOTICE`, `PACK_METADATA.json`, `CITATION.cff`).
- **Preserved Assurance & Provenance Gates:** Retains `verify`, `verify-windows`, `lint-and-typecheck`, `workflow-security`, `reuse-compliance`, `CodeQL` (`python` + `actions`), closed Draft 2020-12 schemas, and SLSA v1 provenance attestations.

## Consumer Attestation Verification

```bash
gh attestation verify gts-software-assurance-kit-v1.2.1.tar.gz \
  --repo GannoK/GTS-Software-Assurance-Kit \
  --signer-workflow GannoK/GTS-Software-Assurance-Kit/.github/workflows/release-evidence.yml \
  --deny-self-hosted-runners
```
