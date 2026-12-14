"""
Socket programming basics: the `socket` module is the low-level foundation
that things like `requests`, web browsers, and every network library are
built on top of. This demo runs a tiny TCP server and client on localhost,
in the same process, using threads, so it's fully self-contained.
"""

import socket
import threading
import time


HOST = "127.0.0.1"  # localhost -- never leaves your own machine
PORT = 65432         # an arbitrary "high" port unlikely to be in use


# ---------------------------------------------------------------------------
# 1. What a socket is
# ---------------------------------------------------------------------------
# A socket is an endpoint for sending/receiving data over a network.
# TCP sockets (socket.SOCK_STREAM) give you a reliable, ordered byte stream
# between two endpoints -- this is what HTTP, and most things you use daily,
# are built on.


# ---------------------------------------------------------------------------
# 2. A minimal server
# ---------------------------------------------------------------------------

def run_server(ready_event: threading.Event, stop_event: threading.Event) -> None:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
            # SO_REUSEADDR lets us restart quickly without "address already in use" errors.
            server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server_socket.bind((HOST, PORT))
            server_socket.listen(1)          # queue up to 1 pending connection
            server_socket.settimeout(2.0)    # don't block forever waiting for a client
            ready_event.set()                # tell the client thread we're ready to accept

            try:
                conn, addr = server_socket.accept()
            except socket.timeout:
                print("[server] no client connected in time, shutting down")
                return

            with conn:
                print(f"[server] connection from {addr}")
                data = conn.recv(1024)  # read up to 1024 bytes
                print(f"[server] received: {data.decode()!r}")

                response = f"Echo: {data.decode()}".encode()
                conn.sendall(response)  # send bytes back to the client
    except OSError as e:
        print(f"[server] could not start (port may be in use or blocked): {e}")
        ready_event.set()  # unblock the client thread so the demo doesn't hang
    finally:
        stop_event.set()


# ---------------------------------------------------------------------------
# 3. A minimal client
# ---------------------------------------------------------------------------

def run_client() -> None:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            client_socket.settimeout(2.0)
            client_socket.connect((HOST, PORT))
            client_socket.sendall(b"Hello, server!")

            response = client_socket.recv(1024)
            print(f"[client] received: {response.decode()!r}")
    except (ConnectionRefusedError, socket.timeout, OSError) as e:
        print(f"[client] could not connect (this can happen if a firewall blocks localhost sockets): {e}")


# ---------------------------------------------------------------------------
# 4. Running server and client together
# ---------------------------------------------------------------------------
# In real life, the server and client are separate programs (often on
# separate machines). Here we run the server on a background thread just so
# this single file demonstrates the full round trip.

def demo_client_server() -> None:
    ready_event = threading.Event()
    stop_event = threading.Event()

    server_thread = threading.Thread(target=run_server, args=(ready_event, stop_event))
    server_thread.start()

    ready_event.wait(timeout=3)  # wait until the server has called listen()
    time.sleep(0.1)              # tiny safety margin
    run_client()

    server_thread.join(timeout=3)


if __name__ == "__main__":
    demo_client_server()
    print("\nThis TCP echo example is the same pattern used by real network")
    print("protocols -- HTTP servers just define a specific message format on top of sockets.")
