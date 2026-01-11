import json
import socket

HOST = "0.0.0.0"
PORT = 9999

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((HOST, PORT))

print(f"Listening on udp://{HOST}:{PORT}")

while True:
    data, addr = sock.recvfrom(4096)
    try:
        # How to load dictionary sent from client
        payload = json.loads(data.decode("utf-8"))
        print(f"Received from {addr}: {payload}")
    except (UnicodeDecodeError, json.JSONDecodeError):
        print(f"Bad data from {addr}: {data!r}")
