#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path, PurePosixPath
from typing import NoReturn

from assurance_audit import audit as assurance_audit

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "OPEN_THIS_FIRST.md",
    "LICENSE",
    "NOTICE",
    "REUSE.toml",
    "ATTRIBUTION.md",
    "THIRD_PARTY_NOTICES.md",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "GOVERNANCE.md",
    "MAINTAINERS.md",
    "ASSURANCE.json",
    "VERSION.txt",
    ".github/CODEOWNERS",
    "PACK_METADATA.json",
    "PUBLIC_RELEASE_READINESS.md",
    "MANIFEST_SHA256.txt",
    "requirements-dev.txt",
    "requirements-lint.txt",
    "security/security_profile.yaml",
    "security/SECURITY_BOUNDARIES.md",
    "schemas/assurance.schema.json",
    "schemas/security-control-evidence.schema.json",
    "00_QUICK_START/QUICK_START_ONE_PAGE.md",
    "01_BEGINNER_GUIDE/02_FIVE_MINUTE_SETUP.md",
    "05_SECURITY/01_MINIMUM_SECURE_SOFTWARE_BASELINE.md",
    "05_SECURITY/08_SLSA_PROVENANCE_PROFILE.md",
    "05_SECURITY/09_SECURE_DEFAULTS_REVIEW.md",
    "05_SECURITY/10_SECURITY_REGRESSION_TAXONOMY.md",
    "09_REFERENCE/05_STANDARDS_CROSSWALK.md",
    "06_TEMPLATES/10_SECURITY_CONTROL_EVIDENCE_TEMPLATE.json",
    "06_TEMPLATES/11_SECURITY_EXCEPTION_TEMPLATE.md",
]


def fail(msg: str) -> NoReturn:
    print(f"FAIL: {msg}")
    raise SystemExit(1)


def verify_manifest(root: Path) -> tuple[list[str], int]:
    errors: list[str] = []
    manifest = root / "MANIFEST_SHA256.txt"
    if not manifest.is_file() or manifest.is_symlink():
        return ["MANIFEST_SHA256.txt missing or symlink"], 0

    resolved_root = root.resolve()
    seen: set[str] = set()
    for lineno, raw in enumerate(manifest.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip():
            continue
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", raw)
        if match is None:
            errors.append(f"invalid manifest line {lineno}")
            continue
        expected, rel = match.groups()
        relative = PurePosixPath(rel)
        if (
            relative.is_absolute()
            or relative.as_posix() != rel
            or any(part in {"..", ".git", "__pycache__", "dist"} for part in relative.parts)
            or relative.name == "MANIFEST_SHA256.txt"
            or "\x00" in rel
        ):
            errors.append(f"invalid manifest path: {rel!r}")
            continue
        if rel in seen:
            errors.append(f"duplicate manifest entry: {rel}")
            continue
        seen.add(rel)
        path = root / rel
        if path.is_symlink() or not path.resolve().is_relative_to(resolved_root) or not path.is_file():
            errors.append(f"manifest file missing or unsafe: {rel}")
            continue
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual != expected:
            errors.append(f"checksum mismatch: {rel}")

    expected_files = {
        p.relative_to(root).as_posix()
        for p in root.rglob("*")
        if p.is_file()
        and p.name != "MANIFEST_SHA256.txt"
        and ".git" not in p.parts
        and "__pycache__" not in p.parts
        and "dist" not in p.parts
    }
    if seen != expected_files:
        missing = sorted(expected_files - seen)
        stale = sorted(seen - expected_files)
        if missing:
            errors.append(f"manifest missing entries: {', '.join(missing[:10])}")
        if stale:
            errors.append(f"manifest has stale entries: {', '.join(stale[:10])}")
    return errors, len(expected_files)


def main() -> int:
    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            fail(f"required file missing: {rel}")

    try:
        meta = json.loads((ROOT / "PACK_METADATA.json").read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        fail(f"PACK_METADATA.json is invalid: {exc}")

    if meta.get("license") != "Apache-2.0 AND CC-BY-4.0":
        fail("PACK_METADATA.json license must be Apache-2.0 AND CC-BY-4.0")
    if meta.get("status") != "public-release":
        fail("PACK_METADATA.json status must be public-release")

    version_txt = (ROOT / "VERSION.txt").read_text(encoding="utf-8").strip()
    if meta.get("version") != version_txt:
        fail(f"PACK_METADATA.json version ({meta.get('version')}) does not match VERSION.txt ({version_txt})")

    manifest_errors, file_count = verify_manifest(ROOT)
    if manifest_errors:
        for err in manifest_errors:
            print(f"MANIFEST_FAIL: {err}")
        fail(f"manifest verification failed ({len(manifest_errors)} error(s))")

    link_pattern = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
    for md in ROOT.rglob("*.md"):
        if ".git" in md.parts or "dist" in md.parts:
            continue
        text = md.read_text(encoding="utf-8", errors="replace")
        for match in link_pattern.finditer(text):
            target = match.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path = target.split("#", 1)[0]
            if target_path and not (md.parent / target_path).resolve().exists():
                fail(f"broken local Markdown link in {md.relative_to(ROOT)}: {target}")

    assurance_failures, manual_controls = assurance_audit()
    if assurance_failures:
        for item in assurance_failures:
            print(f"ASSURANCE_FAIL: {item}")
        fail(f"assurance policy failures: {len(assurance_failures)}")

    print(f"REPOSITORY_VERIFY=PASS files={file_count} manual_controls={len(manual_controls)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
