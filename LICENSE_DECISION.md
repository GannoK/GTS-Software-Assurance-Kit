# License Decision Record

## Active Decision (`v1.2.0` / `Apache-2.0 AND CC-BY-4.0`)

The GTS Software Assurance Kit uses **dual open licensing** governed by [REUSE.toml](REUSE.toml), [LICENSE](LICENSE), and [NOTICE](NOTICE):

- **Apache License 2.0 (`Apache-2.0`)** for executable Python validators (`tools/**`), test suites (`tests/**`), JSON Schemas (`schemas/**`), JSON templates (`06_TEMPLATES/*.json`), CI workflows (`.github/**`), and repository configuration/metadata files.
- **Creative Commons Attribution 4.0 International (`CC-BY-4.0`)** for prose handbooks, guides, prompts, Markdown templates, checklists, and worked examples.

### Rationale

Creative Commons explicitly advises against applying CC licenses to software because CC licenses omit patent grants and software-specific compatibility provisions. Moving executable code and machine-readable schemas to `Apache-2.0` while retaining `CC-BY-4.0` on documentation aligns with open-source best practices, REUSE 3.3 SPDX verification, and `ADR-IP-0001` (Tier 1A Open Contract).

### Historical Continuity

Earlier `v1.1` distributions were published under `CC-BY-4.0`. Those prior grants remain valid and are not retroactively revoked.
