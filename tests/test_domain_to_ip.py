import socket
import unittest
from unittest.mock import patch

from examples.domain_to_ip import domain_to_ip


class DomainToIpTests(unittest.TestCase):
    def test_returns_the_address_of_a_domain(self):
        self.assertEqual(domain_to_ip("localhost"), "127.0.0.1")

    def test_returns_none_when_the_domain_is_not_found(self):
        # Also what happens without an internet connection
        with patch("socket.gethostbyname", side_effect=socket.gaierror):
            self.assertIsNone(domain_to_ip("google.com"))

    def test_returns_none_for_a_mistyped_domain(self):
        self.assertIsNone(domain_to_ip("google..com"))
