# -*- coding: utf-8 -*-
"""Security tests for mandatory server-side authentication configuration."""
import os
import subprocess
import sys
import unittest
from pathlib import Path


BACKEND_DIR = Path(__file__).resolve().parents[1]


class TestRequiredTeacherSecret(unittest.TestCase):
    def _run_config_import(self, secret):
        env = os.environ.copy()
        env.pop("TEACHER_ONLINE_SECRET", None)
        if secret is not None:
            env["TEACHER_ONLINE_SECRET"] = secret
        return subprocess.run(
            [sys.executable, "-c", "import config"],
            cwd=str(BACKEND_DIR),
            env=env,
            capture_output=True,
            text=True,
            timeout=10,
        )

    def test_missing_secret_fails_closed(self):
        result = self._run_config_import(None)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("TEACHER_ONLINE_SECRET is required", result.stderr)

    def test_blank_secret_fails_closed(self):
        result = self._run_config_import("   ")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("TEACHER_ONLINE_SECRET is required", result.stderr)

    def test_explicit_secret_allows_config_import(self):
        result = self._run_config_import("test-only-secret-for-config-import")
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
