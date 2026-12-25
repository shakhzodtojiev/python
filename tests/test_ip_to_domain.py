import socket
import unittest
from unittest.mock import patch

from examples.ip_to_domain import ip_to_domain


class IpToDomainTests(unittest.TestCase):
    def test_returns_the_domain_of_an_address(self):
        answer = ("dns.google", ["8.8.8.8.in-addr.arpa"], ["8.8.8.8"])
        with patch("socket.gethostbyaddr", return_value=answer):
            self.assertEqual(ip_to_domain("8.8.8.8"), "dns.google")

    def test_returns_none_when_the_address_has_no_domain(self):
        with patch("socket.gethostbyaddr", side_effect=socket.herror):
            self.assertIsNone(ip_to_domain("192.0.2.1"))

    def test_returns_none_for_a_mistyped_address(self):
        self.assertIsNone(ip_to_domain("8.8..8.8"))
