import unittest

from hello import greet


class TestGreet(unittest.TestCase):
    def test_default(self):
        self.assertEqual(greet(), "Hello, world!")

    def test_custom_name(self):
        self.assertEqual(greet("John"), "Hello, John!")


if __name__ == "__main__":
    unittest.main()
