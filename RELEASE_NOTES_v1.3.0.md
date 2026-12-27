# GTS Software Assurance Kit v1.3.0

**Release Date:** 2026-12-26
**Supersedes:** `v1.2.1` (documentation-consistency release)

## Highlights

- **PSI-Foundation grounding made explicit:** `README.md` and `OPEN_THIS_FIRST.md` now state that the kit is the operational layer of PSI-Foundation / PSI-Architecture v0.1.1, and map its assurance profiles and control families to the live PSI contracts they answer to — `gts.psi.blast_yield_classifier/v1.0`, `gts.psi.governed_harness_protocol/v1.0`, and `gts.psi.module_independence/v1.0` — alongside `ADR-SEC-0000`, `ADR-IP-0001`, and `09_REFERENCE/05_STANDARDS_CROSSWALK.md`.
- **License wording actually consolidated:** `v1.2.1` moved the source tree to uniform `Apache-2.0` but left prose describing a retired split scheme, in places naming `Apache-2.0` as both halves of a "dual" license. `v1.3.0` completes that migration across `README.md`, `OPEN_THIS_FIRST.md`, `PUBLIC_RELEASE_READINESS.md`, `CONTRIBUTING.md`, `SECURITY.md`, and `security/SECURITY_BOUNDARIES.md`, and adds `LICENSE_DECISION.md` recording what each release was licensed under and stating which files govern if any prose disagrees. One residual remains: the attribution template in `ATTRIBUTION.md` still repeats the retired formula and is carried forward for correction under a follow-up charter.
- **Validators named truthfully:** `security/security_profile.yaml` and `security/SECURITY_BOUNDARIES.md` no longer reference tool names this repository does not ship; the fail-closed boundary names `tools/verify_repository.py`, `tools/assurance_audit.py`, `tools/openssf_readiness.py`, and `tools/check_external_references.py`, and `primary_license_spdx` is a single `Apache-2.0`.
- **Toolchain pin:** lint dependencies moved to hash-locked `ruff==0.17.8`; `mypy==1.20.2` is held with a Dependabot ignore range `>= 2.4.0, < 2.6.0` so type-checking behaviour does not shift under the release.
- **Product naming in active guides:** beginner-facing guides use the product name consistently instead of "starter pack"/"starter kit" prose. Historical v1.1 handbooks and visual artifacts keep their published titles and file names to preserve provenance.
- **Lockstep metadata:** `VERSION.txt`, `PACK_METADATA.json`, and `CITATION.cff` at `1.3.0` / `2026-12-26`; schema titles and the reference-audit `User-Agent` carry the current product name.

## Preserved assurance and provenance gates

`verify`, `verify-windows`, `lint-and-typecheck`, `workflow-security`, `reuse-compliance`, `CodeQL` (`python` + `actions`), closed Draft 2020-12 schemas, `MANIFEST_SHA256.txt` bijection checks, and SLSA v1 provenance attestations are unchanged.

## Consumer Attestation Verification

```bash
gh attestation verify gts-software-assurance-kit-v1.3.0.tar.gz \
  --repo GannoK/GTS-Software-Assurance-Kit \
  --signer-workflow GannoK/GTS-Software-Assurance-Kit/.github/workflows/release-evidence.yml \
  --deny-self-hosted-runners
```
