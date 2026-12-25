# python

A starter project for learning and experimenting with Python.

## Running

```bash
python3 main.py              # Salom, dunyo!
python3 main.py Shakhzod     # Salom, Shakhzod!
python3 -m unittest          # run the tests
```

The program prints its greeting in Uzbek ("Salom" means "Hello").

## Examples

Each example is a small program about one standard module. The argument is optional.

```bash
python3 examples/ip_networks.py 10.0.0.0/30         # the usable IPs of a network
python3 examples/domain_to_ip.py google.com         # the IP address of a domain
python3 examples/ip_to_domain.py 8.8.8.8            # the domain of an IP address
python3 examples/tcp_echo.py "Salom!"               # a message to a TCP server and back
python3 examples/string_methods.py "Learning plan"  # learning-plan.md, learning_plan.py
```

## Requirements

Python 3.11 or newer must be installed: https://www.python.org/downloads/

## Documentation

- Python learning resources in Uzbek: [docs/python-uzbek-resources.md](docs/python-uzbek-resources.md)
- File naming rules and best practices: [docs/file-naming.md](docs/file-naming.md)
- Virtual environment, pip and Django commands: [docs/django-commands.md](docs/django-commands.md)
