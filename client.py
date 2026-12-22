"""Terminal client: python client.py [host] [port]."""
import socket, sys, threading

host = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
port = int(sys.argv[2]) if len(sys.argv) > 2 else 5050
sock = socket.create_connection((host, port))


def receive():
    for line in sock.makefile(encoding="utf-8", errors="replace"):
        print(line, end="")


threading.Thread(target=receive, daemon=True).start()
for line in sys.stdin:
    sock.sendall(line.encode())
