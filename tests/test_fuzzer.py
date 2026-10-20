# ALL GROUP MEMBERS - Fuzzer Testing

import unittest
import os
import json
from src.detector import detect_failure
from src.reporter import generate_report

# PERSON 1

import subprocess
import sys
from pathlib import Path

from src.mutator import (
    delete_byte,
    duplicate_chunk,
    flip_byte,
    insert_byte,
    mutate,
)


class TestMutator(unittest.TestCase):

    def test_flip_byte(self):
        original = b"hello"
        result = flip_byte(original)

        self.assertIsInstance(result, bytes)
        self.assertEqual(len(result), len(original))
        self.assertEqual(original, b"hello")

    def test_insert_byte(self):
        original = b"hello"
        result = insert_byte(original)

        self.assertIsInstance(result, bytes)
        self.assertEqual(len(result), len(original) + 1)

    def test_delete_byte(self):
        original = b"hello"
        result = delete_byte(original)

        self.assertIsInstance(result, bytes)
        self.assertEqual(len(result), len(original) - 1)

    def test_delete_empty_input(self):
        self.assertEqual(delete_byte(b""), b"")

    def test_duplicate_chunk(self):
        original = b"hello"
        result = duplicate_chunk(original)

        self.assertIsInstance(result, bytes)
        self.assertGreater(len(result), len(original))

    def test_mutate(self):
        result = mutate(b"hello")

        self.assertIsInstance(result, bytes)

    def test_mutate_empty_input(self):
        result = mutate(b"")

        self.assertIsInstance(result, bytes)

    def test_invalid_input_type(self):
        with self.assertRaises(TypeError):
            mutate("hello")


class TestMemoryBugTarget(unittest.TestCase):

    def setUp(self):
        project_root = Path(__file__).resolve().parents[1]
        self.target = project_root / "targets" / "memory_bug.py"

    def test_normal_input(self):
        result = subprocess.run(
            [sys.executable, str(self.target)],
            input=b"short input",
            capture_output=True,
        )

        self.assertEqual(result.returncode, 0)

    def test_oversized_input(self):
        result = subprocess.run(
            [sys.executable, str(self.target)],
            input=b"A" * 100,
            capture_output=True,
        )

        self.assertNotEqual(result.returncode, 0)
        
# PERSON 2


# Elise Elkins - Failure Detector Tests
class TestFailureDetector(unittest.TestCase):

    def test_normal_execution(self):
        self.assertEqual(detect_failure(0, False), "NORMAL")

    def test_crash(self):
        self.assertEqual(detect_failure(1, False), "CRASH")

    def test_timeout(self):
        self.assertEqual(detect_failure(0, True), "TIMEOUT")

    def test_timeout_takes_priority(self):
        self.assertEqual(detect_failure(1, True), "TIMEOUT")


if __name__ == "__main__":
    unittest.main()



# Kaya Smith - Reporting Tests
class TestFuzzerReporting(unittest.Testcase):

    def setUp(self):
        self.test_filename = "test_fuzzer_report.json"
        if os.path.exists(self.test_filename):
            os.remove(self.test_filename)

    def test_json_report_creation_and_data_integrity(self):
        generate_report(
            target_program="assertion_target.py",
            input_data="DDD",
            iteration=5,
            failure_type="CRASH", 
            exit_code=1,
            error_output="AssertionError: Critical State Violation",
            filename=self.test_filename
        )

        self.assertTrue(os.path.exists(self.test_filename))

        with open(self.test_filename, 'r') as f:
            saved_data = json.load(f)

        self.assertEqual(len(saved_data), 1)
        self.assertEqual(saved_data[0]["target_program"], "assertion_target.py")
        self.assertEqual(saved_data[0]["input_data"], "DDD")
        self.assertEqual(saved_data[0]["iteration"], 5)
        self.assertEqual(saved_data[0]["failure_type"], "CRASH")
        self.assertEqual(saved_data[0]["eixt_code"], 1)

    def tearDown(self):
        if os.path.exists(self.test_filename):
            os.remove(self.test_filename)

if __name__ == "__main__":
    unittest.main()
# PERSON 4
