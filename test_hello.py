import unittest

from hello import farewell, greet


class TestGreet(unittest.TestCase):
    def test_default(self):
        self.assertEqual(greet(), "Hello, world!")

    def test_custom_name(self):
        self.assertEqual(greet("John"), "Hello, John!")


class TestFarewell(unittest.TestCase):
    def test_default(self):
        self.assertEqual(farewell(), "Goodbye, world!")

    def test_custom_name(self):
        self.assertEqual(farewell("John"), "Goodbye, John!")


if __name__ == "__main__":
    unittest.main()
