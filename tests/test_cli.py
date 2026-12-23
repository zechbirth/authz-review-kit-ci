"""Exercise 22: cover the user-facing CLI validation contract."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CliValidationTests(unittest.TestCase):
    def validate(self, value):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "plan.json"
            path.write_text(json.dumps(value), encoding="utf-8")
            return subprocess.run(
                [sys.executable, "-m", "reviewkit", "validate", "plan", str(path)],
                capture_output=True,
                text=True,
                check=False,
                timeout=15,
            )

    def test_valid_plan_outputs_json(self):
        completed = self.validate([{
            "case_id": "synthetic-1",
            "principal": "reader",
            "resource": "record",
            "action": "read",
            "expected": "deny",
        }])
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(json.loads(completed.stdout), {
            "kind": "plan", "valid": True, "record_count": 1,
        })
        self.assertEqual(completed.stderr, "")

    def test_incomplete_record_returns_error_exit_code(self):
        completed = self.validate([{"case_id": "synthetic-2"}])
        self.assertEqual(completed.returncode, 2)
        self.assertIn("missing or invalid principal", completed.stderr)
        self.assertEqual(completed.stdout, "")
