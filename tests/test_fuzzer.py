# ALL GROUP MEMBERS - Fuzzer Testing

import unittest
import os
import json
from src.detector import detect_failure
from src.reporter import generate_report

# PERSON 1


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