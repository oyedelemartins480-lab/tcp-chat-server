"""Multi-client chat server. Each line a client sends goes to everyone else."""
import socketserver, threading


class Handler(socketserver.StreamRequestHandler):
    def send(self, text):
        self.wfile.write((text + "\n").encode())

    def broadcast(self, text):
        with self.server.lock:
            for other in list(self.server.clients):
                if other is not self:
                    try:
                        other.send(text)
                    except OSError:
                        self.server.clients.discard(other)

    def handle(self):
        self.send("name?")
        name = self.rfile.readline().decode(errors="replace").strip() or "anonymous"
        with self.server.lock:
            self.server.clients.add(self)
        self.send(f"welcome {name}")
        self.broadcast(f"* {name} joined")
        try:
            for line in self.rfile:
                self.broadcast(f"{name}: {line.decode(errors='replace').rstrip()}")
        finally:
            with self.server.lock:
                self.server.clients.discard(self)
            self.broadcast(f"* {name} left")


class ChatServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = daemon_threads = True

    def __init__(self, address):
        super().__init__(address, Handler)
        self.clients, self.lock = set(), threading.Lock()


if __name__ == "__main__":
    with ChatServer(("127.0.0.1", 5050)) as s:
        print("chat server on 127.0.0.1:5050")
        s.serve_forever()
