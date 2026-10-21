
import unittest

from src.executor import execute_target


class TestExecutor(unittest.TestCase):

    def test_valid_input(self):
        result = execute_target(
            "targets/input_validation.py", "25"
        )
        self.assertEqual(result["exit_code"], 0)
        self.assertEqual(result["stdout"], "Access granted.\n")
        self.assertEqual(result["stderr"], "")
        self.assertFalse(result["timed_out"])

    def test_invalid_input(self):
        result = execute_target(
            "targets/input_validation.py", "hello"
        )
        self.assertNotEqual(result["exit_code"], 0)
        self.assertIn("ValueError", result["stderr"])
        self.assertFalse(result["timed_out"])

    def test_timeout(self):
        result = execute_target(
            "targets/input_validation.py", "25",
            timeout=0.000001
        )
        self.assertTrue(result["timed_out"])
        self.assertIsNone(result["exit_code"])

    def test_missing_target(self):
        result = execute_target(
            "targets/does_not_exist.py", "hello"
        )
        self.assertNotEqual(result["exit_code"], 0)
        self.assertIn("No such file", result["stderr"])


if __name__ == "__main__":
    unittest.main()
