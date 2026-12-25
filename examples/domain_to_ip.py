"""Find the IP address of a domain with the standard `socket` module."""

import socket
import sys


def domain_to_ip(domain: str) -> str | None:
    """Return an IPv4 address of the domain, or None if there is no answer.

    A large site like google.com has many servers, so the address can change with
    the time, your location and your DNS server.
    """
    try:
        return socket.gethostbyname(domain)
    except (OSError, UnicodeError):
        # OSError: not found or no internet. UnicodeError: a typo like "google..com"
        return None


def main() -> None:
    # The first argument is the domain: `python3 examples/domain_to_ip.py github.com`
    domain = sys.argv[1] if len(sys.argv) > 1 else "google.com"
    ip = domain_to_ip(domain)
    if ip is None:
        sys.exit(
            f"No IP address found for {domain}. "
            "Check the spelling and your internet connection."
        )
    print(f"IP address of {domain}: {ip}")


if __name__ == "__main__":
    main()
