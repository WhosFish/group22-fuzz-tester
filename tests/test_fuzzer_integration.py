
import json
import os
import tempfile
import unittest

from src.executor import execute_target
from src.fuzzer import run_fuzzer


class TestFuzzerIntegration(unittest.TestCase):

    def test_dos_target_times_out(self):
        """Verify the executor detects the DOS target timeout."""

        result = execute_target(
            "targets/DOS.py",
            "",
            timeout=0.2,
            target_args=["--slow"]
        )

        self.assertTrue(result["timed_out"])
        self.assertIsNone(result["exit_code"])

    def test_fuzzer_reports_timeout(self):
        """Verify the fuzzer classifies and saves a timeout."""

        with tempfile.TemporaryDirectory() as temp_dir:
            report_path = os.path.join(temp_dir, "report.json")

            results = run_fuzzer(
                target_path="targets/DOS.py",
                seed_input=b"test",
                iterations=1,
                timeout=0.2,
                target_args=["--slow"],
                report_filename=report_path
            )

            self.assertEqual(len(results), 1)
            self.assertEqual(results[0]["failure_type"], "TIMEOUT")
            self.assertIsNone(results[0]["exit_code"])

            with open(report_path, "r", encoding="utf-8") as file:
                saved_results = json.load(file)

            self.assertEqual(len(saved_results), 1)
            self.assertEqual(saved_results[0]["failure_type"], "TIMEOUT")


if __name__ == "__main__":
    unittest.main()
