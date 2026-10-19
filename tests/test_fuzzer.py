# ALL GROUP MEMBERS - Fuzzer Testing

import unittest
from src.detector import detect_failure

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



# PERSON 4
