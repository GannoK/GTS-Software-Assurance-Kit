# Third-Party Notices and Dependency Register

This repository does not vendor third-party packages inside its release archives. All development and CI validation tools are hash-locked in `requirements-dev.txt` and `requirements-lint.txt` and installed separately for maintainers and CI runners.

## Validation Dependencies (`requirements-dev.txt`)

| Item | Owner | Version | License | Use in project | Redistribution status |
|---|---|---|---|---|---|
| [jsonschema](https://github.com/python-jsonschema/jsonschema) | Python JSON Schema contributors | 4.26.0 | MIT | Local and CI Draft 2020-12 JSON Schema validation | Installed separately; not vendored |
| [referencing](https://github.com/python-jsonschema/referencing) | Python JSON Schema contributors | 0.37.0 | MIT | Local schema reference resolution with remote retrieval disabled | Installed separately; not vendored |
| [attrs](https://github.com/python-attrs/attrs) | Upstream contributors | 26.1.0 | MIT | Transitive validation dependency | Installed separately; not vendored |
| [jsonschema-specifications](https://github.com/python-jsonschema/jsonschema-specifications) | Python JSON Schema contributors | 2025.9.1 | MIT | Transitive validation dependency | Installed separately; not vendored |
| [rpds-py](https://github.com/crate-py/rpds) | Upstream contributors | 2026.9.1 | MIT | Transitive validation dependency | Installed separately; not vendored |
| [typing_extensions](https://github.com/python/typing_extensions) | Python Software Foundation and contributors | 4.16.0 | PSF-2.0 | Transitive validation dependency | Installed separately; not vendored |

## CI Static Analysis & Workflow Security Tools (`requirements-lint.txt` & GitHub Actions)

| Item | Owner | Version | License | Use in project | Isolation / Redistribution status |
|---|---|---|---|---|---|
| [ruff](https://github.com/astral-sh/ruff) | Astral Software Inc. and contributors | 0.16.6 | MIT | CI-only Python lint and format check | Out-of-process CLI; not vendored or bundled |
| [mypy](https://github.com/python/mypy) | Jukka Lehtosalo and contributors | 1.20.2 | MIT | CI-only static type checking | Out-of-process CLI; not vendored or bundled |
| [mypy_extensions](https://github.com/python/mypy_extensions) | Upstream contributors | 1.2.0 | MIT | Transitive CI dependency of `mypy` | Out-of-process CI tool; not vendored or bundled |
| [librt](https://github.com/mypyc/librt) | Upstream contributors | 0.17.0 | MIT | Transitive CI dependency of `mypy` | Out-of-process CI tool; not vendored or bundled |
| [pathspec](https://github.com/cpburnz/python-pathspec) | Caleb P. Burns and contributors | 1.1.1 | MPL-2.0 | Transitive CI dependency of `mypy` | Weak file-level copyleft (`MPL-2.0`); strictly out-of-process in ephemeral CI lint jobs, never imported by `tools/*.py`, never bundled |
| [zizmor](https://github.com/zizmorcore/zizmor) | William Woodruff and contributors | 1.33.1 | MIT | CI-only offline GitHub Actions security audit | Out-of-process CLI; not vendored or bundled |
| [actionlint-py](https://github.com/rhysd/actionlint) | rhysd and packaging contributors | 1.7.12.25 | MIT | CI-only GitHub Actions workflow linter | Out-of-process CLI; not vendored or bundled |
| [fsfe/reuse-action](https://github.com/fsfe/reuse-action) | Free Software Foundation Europe e.V. | v6.0.0 | GPL-3.0-or-later | Out-of-process Docker CI check for REUSE 3.3 compliance | Quarantined CI container; never linked, vendored, or bundled |
