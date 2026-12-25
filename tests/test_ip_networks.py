import unittest

from examples.ip_networks import usable_ips
from tests.run_example import run_example


class UsableIpsTests(unittest.TestCase):
    def test_leaves_out_network_and_broadcast_addresses(self):
        ips = list(usable_ips("192.168.1.0/30"))
        self.assertEqual(ips, ["192.168.1.1", "192.168.1.2"])

    def test_accepts_an_address_inside_the_network(self):
        ips = list(usable_ips("192.168.1.2/30"))
        self.assertEqual(ips, ["192.168.1.1", "192.168.1.2"])


class ProgramTests(unittest.TestCase):
    def test_lists_a_whole_network_without_arguments(self):
        lines = run_example("ip_networks.py").stdout.splitlines()
        self.assertEqual(lines[1], "192.168.1.1")
        self.assertEqual(lines[-1], "Number of usable IPs: 254")

    def test_wrong_network_gives_a_message_instead_of_a_traceback(self):
        result = run_example("ip_networks.py", "192.168.1.0/33")
        self.assertEqual(result.returncode, 1)
        self.assertNotIn("Traceback", result.stderr)
        self.assertIn("192.168.1.0/33", result.stderr)
