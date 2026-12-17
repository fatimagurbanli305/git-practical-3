import unittest

from app import greet


class TestGreet(unittest.TestCase):
    def test_greets_named_user(self):
        self.assertEqual(greet("Fatima"), "Hello, Fatima!")

    def test_empty_name_uses_guest(self):
        self.assertEqual(greet(""), "Hello, Guest!")

    def test_whitespace_only_name_uses_guest(self):
        self.assertEqual(greet("   "), "Hello, Guest!")

    def test_trims_leading_and_trailing_spaces(self):
        self.assertEqual(greet("  Fatima  "), "Hello, Fatima!")

    def test_none_uses_guest(self):
        self.assertEqual(greet(None), "Hello, Guest!")


if __name__ == "__main__":
    unittest.main()
