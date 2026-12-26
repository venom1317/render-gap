import unittest
from main import analyze


class Tests(unittest.TestCase):
    def test_gap(self):
        self.assertEqual(analyze("a1.png\na3.png")["a#.png"]["missing_inclusive"], [[2, 2]])

    def test_groups(self):
        self.assertEqual(len(analyze("a1.png\na01.png")), 2)

    def test_bad(self):
        self.assertRaises(ValueError, analyze, "bad")
