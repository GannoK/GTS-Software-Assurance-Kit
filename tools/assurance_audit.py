#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator
from referencing import Registry

ROOT = Path(__file__).resolve().parents[1]
RESULT_STATES = {"PASS", "FAIL", "MANUAL", "N/A", "UNKNOWN", "WAIVED"}
SHA40 = re.compile(r"^[0-9a-f]{40}$")
USES = re.compile(r"^\s*-?\s*uses:\s*([^@\s]+)@([^\s#]+)", re.MULTILINE)


def validate_json_schema(instance: Any, schema_path: Path) -> list[str]:
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, registry=Registry())
    errors: list[str] = []
    for err in sorted(validator.iter_errors(instance), key=lambda item: (list(item.absolute_path), item.message)):
        loc = ".".join(str(part) for part in err.absolute_path) or "<root>"
        errors.append(f"{schema_path.name} ({loc}): {err.message}")
    return errors


def is_full_sha(ref: str) -> bool:
    return bool(SHA40.fullmatch(ref))


def workflow_findings(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    try:
        display = path.relative_to(ROOT).as_posix()
    except ValueError:
        display = path.as_posix()
    findings: list[str] = []
    for action, ref in USES.findall(text):
        if action.startswith("./"):
            continue
        if not is_full_sha(ref):
            findings.append(f"{display}: unpinned action {action}@{ref}")
    if "permissions:" not in text:
        findings.append(f"{display}: missing explicit permissions")
    if re.search(r"permissions:\s*write-all\b", text):
        findings.append(f"{display}: forbidden permissions: write-all")

    in_top_permissions = False
    for raw_line in text.splitlines():
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if not raw_line[0].isspace():
            in_top_permissions = False
            if stripped == "jobs:":
                break
            if stripped.startswith("permissions:"):
                val = stripped.split(":", 1)[1].strip()
                if val in {"write-all", "read-all"}:
                    findings.append(f"{display}: top-level permissions must not use {val}")
                elif not val:
                    in_top_permissions = True
        elif in_top_permissions and re.search(r":\s*write\b", stripped):
            findings.append(f"{display}: top-level write permission must be scoped to job level ({stripped})")

    checkout_count = len(re.findall(r"uses:\s*actions/checkout@", text))
    no_persist_count = len(re.findall(r"persist-credentials:\s*false\b", text))
    if checkout_count > no_persist_count:
        findings.append(f"{display}: every checkout step must disable credential persistence")
    return findings


def expired_exception(path: Path, today: date | None = None) -> bool:
    current = today or datetime.now(UTC).date()
    text = path.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"Review or expiration date:\s*(\d{4}-\d{2}-\d{2})", text)
    if not match:
        return False
    try:
        return date.fromisoformat(match.group(1)) < current
    except ValueError:
        return True


def audit() -> tuple[list[str], list[str]]:
    failures: list[str] = []
    manual: list[str] = []

    required = [
        "ASSURANCE.json",
        "GOVERNANCE.md",
        "MAINTAINERS.md",
        ".github/CODEOWNERS",
        "SECURITY.md",
        "NOTICE",
        "REUSE.toml",
        "THIRD_PARTY_NOTICES.md",
        "security/security_profile.yaml",
        "security/SECURITY_BOUNDARIES.md",
        "schemas/assurance.schema.json",
        "schemas/security-control-evidence.schema.json",
        "09_REFERENCE/05_STANDARDS_CROSSWALK.md",
        "05_SECURITY/08_SLSA_PROVENANCE_PROFILE.md",
        "05_SECURITY/09_SECURE_DEFAULTS_REVIEW.md",
        "05_SECURITY/10_SECURITY_REGRESSION_TAXONOMY.md",
        "06_TEMPLATES/10_SECURITY_CONTROL_EVIDENCE_TEMPLATE.json",
        "06_TEMPLATES/11_SECURITY_EXCEPTION_TEMPLATE.md",
    ]
    for rel in required:
        if not (ROOT / rel).is_file():
            failures.append(f"missing required assurance artifact: {rel}")

    try:
        manifest = json.loads((ROOT / "ASSURANCE.json").read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        failures.append(f"ASSURANCE.json invalid: {exc}")
        manifest = {}
    else:
        schema_path = ROOT / "schemas" / "assurance.schema.json"
        if schema_path.is_file():
            failures.extend(validate_json_schema(manifest, schema_path))

    if set(manifest.get("result_states", [])) != RESULT_STATES:
        failures.append(f"ASSURANCE.json result_states must equal {sorted(RESULT_STATES)}")

    evidence_tpl_path = ROOT / "06_TEMPLATES" / "10_SECURITY_CONTROL_EVIDENCE_TEMPLATE.json"
    evidence_schema_path = ROOT / "schemas" / "security-control-evidence.schema.json"
    if evidence_tpl_path.is_file() and evidence_schema_path.is_file():
        try:
            evidence_tpl = json.loads(evidence_tpl_path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            failures.append(f"10_SECURITY_CONTROL_EVIDENCE_TEMPLATE.json invalid: {exc}")
        else:
            failures.extend(validate_json_schema(evidence_tpl, evidence_schema_path))

    workflows = ROOT / ".github" / "workflows"
    if workflows.is_dir():
        for path in sorted(workflows.glob("*.y*ml")):
            failures.extend(workflow_findings(path))

    exceptions = ROOT / "assurance" / "exceptions"
    if exceptions.is_dir():
        for path in sorted(exceptions.glob("*.md")):
            if expired_exception(path):
                failures.append(f"expired security exception: {path.relative_to(ROOT)}")

    manual.extend(
        [
            "threat_model_quality",
            "cryptographic_design_review",
            "security_test_coverage",
            "two_person_review_where_required",
            "vulnerability_response_performance",
        ]
    )
    return failures, manual


def main() -> int:
    failures, manual = audit()
    for item in manual:
        print(f"MANUAL: {item}")
    for item in failures:
        print(f"FAIL: {item}")
    if failures:
        print(f"ASSURANCE_AUDIT=FAIL failures={len(failures)} manual={len(manual)}")
        return 1
    print(f"ASSURANCE_AUDIT=PASS failures=0 manual={len(manual)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
