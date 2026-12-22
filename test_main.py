import socket, threading
from server import ChatServer


def join(port, name):
    s = socket.create_connection(("127.0.0.1", port), timeout=5)
    f = s.makefile("rw")
    assert f.readline() == "name?\n"
    f.write(name + "\n"); f.flush()
    assert f.readline() == f"welcome {name}\n"
    return f


def test_chat():
    with ChatServer(("127.0.0.1", 0)) as server:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        port = server.server_address[1]
        a = join(port, "ada")
        b = join(port, "bola")
        assert a.readline() == "* bola joined\n"
        b.write("hi\n"); b.flush()
        assert a.readline() == "bola: hi\n"
        server.shutdown()
