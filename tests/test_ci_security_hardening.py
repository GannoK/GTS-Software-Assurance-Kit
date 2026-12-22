from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import openssf_readiness

import assurance_audit
import build_release_evidence
import verify_repository


class CiSecurityHardeningTests(unittest.TestCase):
    def test_top_level_write_and_read_all_permissions_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            for label, content, needle in (
                (
                    "top-level-write",
                    "permissions:\n  contents: read\n  security-events: write\njobs:\n  a:\n    steps: []\n",
                    "top-level write permission",
                ),
                (
                    "top-level-read-all",
                    "permissions: read-all\njobs:\n  a:\n    steps: []\n",
                    "must not use read-all",
                ),
                (
                    "write-all",
                    "permissions: write-all\njobs:\n  a:\n    steps: []\n",
                    "write-all",
                ),
            ):
                with self.subTest(case=label):
                    wf = Path(td) / f"{label}.yml"
                    wf.write_text(content, encoding="utf-8", newline="\n")
                    findings = assurance_audit.workflow_findings(wf)
                    self.assertTrue(any(needle in item for item in findings), findings)

    def test_job_scoped_write_with_top_level_contents_read_allowed(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            wf = Path(td) / "good.yml"
            wf.write_text(
                "permissions:\n  contents: read\njobs:\n  analyze:\n    permissions:\n"
                "      security-events: write\n    steps:\n"
                "      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1\n"
                "        with:\n          persist-credentials: false\n",
                encoding="utf-8",
                newline="\n",
            )
            self.assertEqual(assurance_audit.workflow_findings(wf), [])

    def test_second_checkout_without_persist_credentials_false_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            wf = Path(td) / "two_checkouts.yml"
            wf.write_text(
                "permissions:\n  contents: read\njobs:\n  a:\n    steps:\n"
                "      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1\n"
                "        with:\n          persist-credentials: false\n"
                "      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1\n",
                encoding="utf-8",
                newline="\n",
            )
            findings = assurance_audit.workflow_findings(wf)
            self.assertTrue(any("credential persistence" in item for item in findings), findings)

    def test_manifest_rejects_path_traversal_duplicates_and_drift(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td)
            sample = repo / "hello.txt"
            sample.write_bytes(b"hello\n")
            digest = hashlib.sha256(b"hello\n").hexdigest()

            (repo / "MANIFEST_SHA256.txt").write_text(
                f"{digest}  ../escape.txt\n{digest}  hello.txt\n{digest}  hello.txt\n",
                encoding="utf-8",
                newline="\n",
            )
            errors, _ = verify_repository.verify_manifest(repo)
            self.assertTrue(any("invalid manifest path" in err for err in errors), errors)
            self.assertTrue(any("duplicate manifest entry" in err for err in errors), errors)

            (repo / "MANIFEST_SHA256.txt").write_text(
                f"{'0' * 64}  hello.txt\n",
                encoding="utf-8",
                newline="\n",
            )
            drift_errors, _ = verify_repository.verify_manifest(repo)
            self.assertTrue(any("checksum mismatch" in err for err in drift_errors), drift_errors)

    def test_closed_schemas_reject_unexpected_properties(self) -> None:
        for schema_path in sorted((ROOT / "schemas").glob("*.schema.json")):
            schema_obj = json.loads(schema_path.read_text(encoding="utf-8"))
            self.assertIs(
                schema_obj.get("additionalProperties"),
                False,
                f"{schema_path.name} must enforce additionalProperties: false",
            )

        for doc_rel, schema_name in (
            ("ASSURANCE.json", "assurance.schema.json"),
            ("06_TEMPLATES/10_SECURITY_CONTROL_EVIDENCE_TEMPLATE.json", "security-control-evidence.schema.json"),
        ):
            payload = json.loads((ROOT / doc_rel).read_text(encoding="utf-8"))
            self.assertEqual(assurance_audit.validate_json_schema(payload, ROOT / "schemas" / schema_name), [])
            payload["unexpected_untrusted_key"] = True
            errors = assurance_audit.validate_json_schema(payload, ROOT / "schemas" / schema_name)
            self.assertTrue(errors, f"{schema_name} failed to reject unexpected property")

    def test_deterministic_archive_is_byte_reproducible(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td)
            (repo / "README.md").write_bytes(b"starter\n")
            (repo / "tools").mkdir()
            (repo / "tools" / "check.py").write_bytes(b"print('ok')\n")
            tracked = ["README.md", "tools/check.py"]
            first = build_release_evidence.deterministic_archive("pkg-v1.2.0", tracked, root=repo)
            second = build_release_evidence.deterministic_archive("pkg-v1.2.0", tracked, root=repo)
            self.assertEqual(first, second)

    def test_openssf_readiness_passes(self) -> None:
        self.assertEqual(openssf_readiness.main(), 0)


if __name__ == "__main__":
    unittest.main()
