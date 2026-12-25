"""Find the domain of an IP address with the standard `socket` module."""

import socket
import sys


def ip_to_domain(ip: str) -> str | None:
    """Return the domain of an IP address, or None if there is no answer.

    The domain can differ from the name of the site: addresses of google.com lead
    to names ending in 1e100.net, a domain Google uses for its servers.
    """
    try:
        return socket.gethostbyaddr(ip)[0]
    except (OSError, UnicodeError):
        # OSError: not found or no internet. UnicodeError: a typo like "8.8..8.8"
        return None


def main() -> None:
    # The first argument is the address: `python3 examples/ip_to_domain.py 1.1.1.1`
    ip = sys.argv[1] if len(sys.argv) > 1 else "8.8.8.8"
    domain = ip_to_domain(ip)
    if domain is None:
        sys.exit(
            f"No domain found for {ip}. Check the address and your internet connection."
        )
    print(f"Domain of {ip}: {domain}")


if __name__ == "__main__":
    main()
