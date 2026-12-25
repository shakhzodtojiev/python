import unittest

from main import greet


class GreetTests(unittest.TestCase):
    def test_greets_world_when_name_is_empty(self):
        self.assertEqual(greet(""), "Salom, dunyo!")
        self.assertEqual(greet("   "), "Salom, dunyo!")

    def test_greets_given_name(self):
        self.assertEqual(greet("Shakhzod"), "Salom, Shakhzod!")
