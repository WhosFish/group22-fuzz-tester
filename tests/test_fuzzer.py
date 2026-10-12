# ALL GROUP MEMBERS - Fuzzer Testing

import unittest
from src.detector import detect_failure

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



# PERSON 4