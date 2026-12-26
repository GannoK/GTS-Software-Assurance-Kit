# Security Boundaries and Blast Radius Matrix (`ADR-SEC-0000` v1.1)

This document records the concrete security boundaries, active profiles, and blast-radius controls for **GTS Software Assurance Kit** (`GannoK/GTS-Software-Assurance-Kit`).

## Active Profiles

- `A_CORE_CONTAINMENT`: repository manifest integrity, symlink/path-traversal rejection, closed Draft 2020-12 schemas, and REUSE 3.3 / `ADR-IP-0001` licensing boundaries.
- `B_EPHEMERAL_PROVENANCE`: pinned 40-char workflow SHAs, least-privilege job-scoped permissions, hash-locked dependencies, CodeQL SAST, and SLSA v1 release attestations.

## 4. Blast Radius Matrix

| Boundary Domain | Threat / Failure Mode | Enforced Control | Verification Gate | Blast Radius if Bypassed |
|---|---|---|---|---|
| **Repository Integrity** | Silent file tampering, manifest path traversal, or symlink escape | `MANIFEST_SHA256.txt` bijection + `PurePosixPath` / `is_relative_to` checks in `tools/verify_repository.py` | `python -B tools/verify_repository.py` (Ubuntu + Windows) | Tampered prompts, templates, or scripts in downstream clones |
| **CI/CD Supply Chain** | Mutable action tags, excessive token scopes (`TokenPermissionsID`), or workflow injection | 40-char SHA pinning, top-level `permissions: contents: read`, job-scoped writes, `persist-credentials: false`, Dependabot 7-day cooldown | `zizmor --offline --strict-collection .`, `actionlint`, `tools/assurance_audit.py`, `CodeQL` (`python` + `actions`) | Compromised `GITHUB_TOKEN` or forged release attestation |
| **Schema & Assurance Contracts** | Unchecked extra fields or silently drifting security evidence templates | Closed Draft 2020-12 schemas (`additionalProperties: false`) with remote `$ref` retrieval disabled | `tools/assurance_audit.py` + `tests/test_ci_security_hardening.py` | Malformed assurance metadata accepted as valid |
| **Release Provenance** | Unverified or self-hosted runner artifacts promoted as official releases | Deterministic `.tar.gz` (`uid/gid/mtime=0`, normalized modes) + `actions/attest` SLSA v1 provenance + offline `.sigstore.json` | `gh attestation verify --deny-self-hosted-runners` | Supply-chain substitution of downloaded release archive |
| **IP & License Airlock (`ADR-IP-0001`)** | Copyleft contamination or ambiguous dual-license boundaries | REUSE 3.3 (single `Apache-2.0` across code, schemas, and docs), `NOTICE`, `THIRD_PARTY_NOTICES.md`, CI-only isolation of `pathspec`/`reuse-action` | `reuse lint` + `validate_security_profile.py --require-reuse-cli` | Downstream licensing ambiguity or IP contamination |

## Consumer Attestation Verification

```bash
gh attestation verify gts-software-assurance-kit-v1.3.0.tar.gz \
  --repo GannoK/GTS-Software-Assurance-Kit \
  --signer-workflow GannoK/GTS-Software-Assurance-Kit/.github/workflows/release-evidence.yml \
  --deny-self-hosted-runners
```

For air-gapped verification, validate against the companion `release-archive.sigstore.json` bundle and pinned Sigstore trusted root.
