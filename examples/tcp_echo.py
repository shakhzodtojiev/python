"""Send a message to a TCP server and get it back with the standard `socket` module.

The server and the client both run inside this program, on your own computer, so
no internet connection is needed.
"""

import socket
import sys
import threading


def read_all(connection: socket.socket) -> bytes:
    """Read until the other side has nothing more to send."""
    pieces = []
    # TCP delivers a long message in pieces; an empty piece means the end
    while piece := connection.recv(4096):
        pieces.append(piece)
    return b"".join(pieces)


def serve_one_client(server: socket.socket) -> None:
    """Wait for a client, read its whole message and send it back."""
    connection, _address = server.accept()
    with connection:
        connection.sendall(read_all(connection))


def echo(message: str) -> str:
    """Send the message to a local echo server and return the reply."""
    # Port 0 lets the system pick any free port
    with socket.create_server(("127.0.0.1", 0)) as server:
        threading.Thread(target=serve_one_client, args=(server,), daemon=True).start()
        with socket.create_connection(server.getsockname()) as client:
            client.sendall(message.encode())
            client.shutdown(socket.SHUT_WR)  # tells the server the message is complete
            return read_all(client).decode()


def main() -> None:
    # The first argument is the message: `python3 examples/tcp_echo.py "Yaxshimisiz?"`
    message = sys.argv[1] if len(sys.argv) > 1 else "Salom!"
    print(f"Sent:     {message}")
    print(f"Received: {echo(message)}")


if __name__ == "__main__":
    main()
