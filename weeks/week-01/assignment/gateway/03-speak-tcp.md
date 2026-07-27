# Assignment 3 — Speak TCP by hand

**Difficulty:** ⭐⭐⭐ **Where:** `iot-gateway/experiments/`

## The idea

Tomorrow you will write four lines of FastAPI and get a working web API. Before that
happens, you should find out **what those four lines are doing for you**.

So today you write a network server with no framework at all. Just a socket: the raw
"two programs, one connection" primitive that everything else — HTTP, MQTT, your
gateway — is built on top of.

This code is not part of the gateway. It exists so that assignment 4 feels like
someone handed you a gift.

## Steps

### 1. An echo server

`experiments/echo_server.py` — accept a connection, read what arrives, send it back.

```python
import socket

HOST, PORT = "127.0.0.1", 9000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    print(f"listening on {HOST}:{PORT}")

    while True:
        conn, address = server.accept()
        with conn:
            print(f"connected by {address}")
            data = conn.recv(1024)
            if not data:
                continue
            conn.sendall(data)
```

### 2. A client

`experiments/echo_client.py` — connect, send `HELLO`, print what comes back.

Write this one yourself. It is about eight lines, and the symmetry with the server is
the lesson.

Run the server in one terminal, the client in another. You should see `HELLO`.

### 3. Change the protocol

Now make the server answer `hello` instead — lowercase. You have just changed a
protocol. Nobody had to agree with you, because you own both ends.

### 4. Change it again

Make the server reply with the **length** of what it received: send `HELLO`, get back
`5`.

Notice what you had to do: turn an integer into bytes. The socket only carries bytes.
Any meaning beyond that is an agreement between the two programs.

### 5. Now break it deliberately

With the server running, connect using a web browser: `http://127.0.0.1:9000`.

Look at what your server prints. The browser sent something like:

```
GET / HTTP/1.1
Host: 127.0.0.1:9000
User-Agent: Mozilla/5.0 ...
```

**That is HTTP.** Text, over a socket, in a shape both sides agreed on in advance.
Your server echoed it back, the browser could not make sense of the reply, and the
page failed to load.

## Reflection — answer in `docs/tcp-notes.md`

1. Your echo server does not know where one message ends and the next begins. What
   would you have to invent to send two messages on one connection?
2. What did the browser expect back, that your server did not send?
3. FastAPI gives you `@app.get("/")`. Name three things from this exercise that it is
   handling on your behalf.

## Done when

- [ ] `echo_server.py` and `echo_client.py` work together
- [ ] The server has been through all three behaviours (echo, lowercase, length)
- [ ] You have seen a real HTTP request arrive at your own socket
- [ ] `docs/tcp-notes.md` answers the three questions
- [ ] Committed — this is part of your week's history even though it is not part of the app

## Check yourself

```bash
python check_gateway.py --repo . 3
```

## Common mistakes

- **Port already in use.** You left the old server running, or you removed `SO_REUSEADDR`. Change the port or stop the old process.
- **The client hangs.** `recv` waits for data that is never coming — usually because the server already closed the connection or is waiting on you.
- **Sending a `str`.** Sockets take bytes: `.encode()` on the way out, `.decode()` on the way in. This is not an inconvenience, it is the truth about networks.
- **Skipping step 5.** It is the whole point of the assignment.
