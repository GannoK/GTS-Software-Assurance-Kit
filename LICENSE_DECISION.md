# License Decision Record

## Active Decision (`v1.3.0` / `Apache-2.0`)

The GTS Software Assurance Kit is released under a **single license: the Apache License 2.0 (`Apache-2.0`)**, applied uniformly across the whole repository and recorded in [REUSE.toml](REUSE.toml), [LICENSE](LICENSE), and [NOTICE](NOTICE).

`Apache-2.0` covers, without distinction:

- executable Python validators (`tools/**`) and test suites (`tests/**`);
- JSON Schemas (`schemas/**`) and JSON templates (`06_TEMPLATES/*.json`);
- CI workflows (`.github/**`) and repository configuration/metadata files;
- prose handbooks, guides, prompts, Markdown templates, checklists, and worked examples.

### Rationale

`Apache-2.0` is a single permissive license that carries an explicit patent grant, trademark-neutral wording, and a clear redistribution path for code and documentation alike. Publishing one license removes the per-artifact ambiguity of a split scheme, keeps the [REUSE 3.3](https://reuse.software/spec-3.3/) SPDX inventory to a single identifier, and satisfies `ADR-IP-0001` (Tier 1A Open Contract), which requires that every distributed artifact carry one unambiguous, machine-checkable license.

### Historical Continuity

License terms are granted per release and are never retroactively revoked:

- **`v1.1`** (published 2026-09-07) selected `CC-BY-4.0` for original authored content, with attribution guidance. That grant remains valid for `v1.1` artifacts.
- **`v1.2.0`** reconciled an explicit split scheme: `Apache-2.0` for executable code, schemas, workflows, and JSON templates; `CC-BY-4.0` for documentation, guides, prompts, and handbooks. Both grants remain valid for `v1.2.0` artifacts.
- **`v1.2.1`** switched the source tree to uniform `Apache-2.0` and removed `LICENSES/CC-BY-4.0.txt`, but several prose statements were left describing the retired split scheme — in places producing text that named `Apache-2.0` as both halves of a "dual" license.
- **`v1.3.0`** completes that consolidation: `LICENSE_DECISION.md`, `README.md`, `OPEN_THIS_FIRST.md`, `PUBLIC_RELEASE_READINESS.md`, `CONTRIBUTING.md`, `SECURITY.md`, and `security/SECURITY_BOUNDARIES.md` now describe one license, and `Apache-2.0` is the only license applied to new releases.

### Authority

This record is authoritative. `REUSE.toml`, `LICENSE`, and `NOTICE` are the machine-checkable terms; where any other file in the repository still repeats the retired split-license formula, this record and those three files govern. One such file remains at `v1.3.0` — the attribution template in `ATTRIBUTION.md` — and is scheduled for correction under a follow-up charter rather than being altered outside an operator authorization.

Anyone relying on an earlier release keeps the terms that release shipped with. Redistribution of `v1.3.0` material, or of material added after `v1.3.0`, is under `Apache-2.0` only.
