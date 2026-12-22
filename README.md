# tcp-chat-server

Multi-client chat over sockets.

## Run

```bash
python server.py
# in other terminals
python client.py
```

The server listens on this computer only. There is no login or encryption, so do not expose it to the internet.

## Concepts practised

- Sockets
- Threading server
- Broadcasting with a lock

## Tests

```bash
pytest
```
