"""List the usable IP addresses of a network with the standard `ipaddress` module."""

import ipaddress
import sys
from collections.abc import Iterator


def usable_ips(network: str) -> Iterator[str]:
    """Return the addresses of a network that can be given to devices.

    In 192.168.1.0/24 the first address (.0) names the network and the last one
    (.255) is the broadcast address, so both are left out.
    """
    # strict=False also accepts an address inside the network, like 192.168.1.7/24
    return map(str, ipaddress.ip_network(network, strict=False).hosts())


def main() -> None:
    # The first argument is the network: `python3 examples/ip_networks.py 10.0.0.0/30`
    network = sys.argv[1] if len(sys.argv) > 1 else "192.168.1.0/24"
    try:
        ips = usable_ips(network)
    except ValueError as error:
        sys.exit(str(error))

    print(f"Usable IPs in {network}:")
    count = 0
    for ip in ips:
        print(ip)
        count += 1
    print(f"Number of usable IPs: {count}")


if __name__ == "__main__":
    main()
