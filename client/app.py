import json
import random
import socket

SERVER_IP = "127.0.0.1"
SERVER_PORT = 9999

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# How to send a dictionary via socket
msg_dict = {"price": random.randint(0, 100)}
msg_bytes = json.dumps(msg_dict).encode("utf-8")
sock.sendto(msg_bytes, (SERVER_IP, SERVER_PORT))

print(f"Sent {len(msg_bytes)} bytes to {SERVER_IP}:{SERVER_PORT}")
