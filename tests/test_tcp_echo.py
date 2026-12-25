import unittest

from examples.tcp_echo import echo


class EchoTests(unittest.TestCase):
    def test_returns_the_same_message(self):
        self.assertEqual(echo("Salom!"), "Salom!")

    def test_returns_a_long_message_whole(self):
        # Several megabytes with a letter that takes two bytes, so the message
        # arrives in many pieces and some pieces end in the middle of a letter
        message = "Oʻzbekiston " * 300_000
        self.assertEqual(echo(message), message)
