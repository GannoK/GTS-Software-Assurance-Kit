# Contributing

Thank you for helping improve the GTS Software Assurance Kit.

This project is intentionally beginner-friendly, but its security and engineering guidance must remain technically defensible.

## Before opening a pull request

1. Keep the change focused and explain the problem it solves.
2. Distinguish observed facts from assumptions and recommendations.
3. Do not weaken a security boundary merely to make a workflow easier.
4. Prefer authoritative primary sources for standards and security claims.
5. Do not paste copyrighted standards text into the repository unless its license permits redistribution.
6. Check links, filenames, cross-references, and `REUSE.toml` coverage (`reuse lint`).
7. Install hash-locked dependencies and run verification from the repository root:
   - `python -m pip install --require-hashes --no-deps -r requirements-dev.txt`
   - `python -B tools/verify_repository.py`
   - `python -B tools/assurance_audit.py`
   - `python -B tools/openssf_readiness.py`
   - `python -B -m unittest discover -s tests -v`
8. Regenerate `MANIFEST_SHA256.txt` with LF line endings and explain how you verified the change.

## AI-generated contributions

AI assistance is allowed. The contributor remains responsible for reviewing, testing, sourcing, and licensing what they submit. Do not submit generated material that you cannot reasonably verify or that may reproduce third-party copyrighted material without permission.

## Contribution license

By submitting a contribution to this repository, you agree that your contribution may be distributed under the repository's dual open license (`Apache-2.0` for executable code, schemas, workflows, and JSON templates; `Apache-2.0` for prose documentation, guides, prompts, and checklists) as mapped in [REUSE.toml](REUSE.toml) and [LICENSE](LICENSE), unless a file explicitly states different terms.

## Pull requests

A good pull request should state:

- what changed;
- why it changed;
- security or assurance impact;
- evidence or references;
- verification performed;
- any remaining uncertainty.
