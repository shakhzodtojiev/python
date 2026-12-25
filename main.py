"""A simple starter Python program."""

import sys


def greet(name: str) -> str:
    """Return a greeting for the given name (in Uzbek)."""
    name = name.strip()
    if not name:
        return "Salom, dunyo!"
    return f"Salom, {name}!"


def main() -> None:
    # The first argument is used as the name: `python3 main.py Shakhzod`
    name = sys.argv[1] if len(sys.argv) > 1 else ""
    print(greet(name))


if __name__ == "__main__":
    main()
