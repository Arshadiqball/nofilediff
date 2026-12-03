import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import prteacher

class PRTeacherTests(unittest.TestCase):
    def test_lesson_contains_the_three_parts(self):
        text = prteacher.lesson("+ gate()", "test_gate", "jobs need proof")
        self.assertIn("What changed:", text)
        self.assertIn("+ gate()", text)
        self.assertIn("jobs need proof", text)
        self.assertIn("test_gate", text)

    def test_blank_why_rejected(self):
        with self.assertRaises(ValueError):
            prteacher.lesson("diff", "test_gate", " ")

    def test_blank_diff_rejected(self):
        with self.assertRaises(ValueError):
            prteacher.lesson(" ", "test_gate", "why")

    def test_ends_with_newline(self):
        self.assertTrue(prteacher.lesson("diff", "test_gate", "why").endswith("\n"))

if __name__ == "__main__":
    unittest.main()
