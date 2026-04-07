#!/usr/bin/env python3
"""Raw UDP server that responds 'Gutentag, World!' to any datagram.

Run: python3 server.py
Send: echo "hi" | nc -u localhost 9001
"""
import socket

HOST = ''
PORT = 9001

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server:
    server.bind((HOST, PORT))
    print(f'UDP server listening on port {PORT}')
    while True:
        data, addr = server.recvfrom(1024)
        server.sendto(b'Gutentag, World!\n', addr)
