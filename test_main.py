"""Gate tests for the One-Line Language Roast entry.

Run with: python3 -m unittest test_main -v
"""

import tempfile
import unittest
from pathlib import Path

import main


class RoastGateTest(unittest.TestCase):
    def test_single_line(self):
        text = main.render()
        self.assertNotIn("\n", text)
        self.assertNotIn("\r", text)

    def test_length_within_gate(self):
        text = main.render()
        self.assertGreaterEqual(len(text), 1)
        self.assertLessEqual(len(text), 160)

    def test_not_only_whitespace(self):
        self.assertTrue(main.render().strip())

    def test_language_is_clear(self):
        self.assertIn("PHP", main.render())

    def test_deterministic(self):
        self.assertEqual(main.render(), main.render())

    def test_write_entry_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "nested" / "entry.txt"
            written = main.write_entry(target)
            self.assertEqual(written, target)
            self.assertEqual(target.read_text(encoding="utf-8"), main.render())


if __name__ == "__main__":
    unittest.main()
