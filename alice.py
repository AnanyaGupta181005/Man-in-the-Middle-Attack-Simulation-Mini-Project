import socket
import random

HOST = '192.168.1.20'   # Attacker IP
PORT = 8000

p = 23
g = 5

a = random.randint(1, 20)
A = pow(g, a, p)

alice = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
alice.connect((HOST, PORT))

alice.sendall(str(A).encode())

B = int(alice.recv(1024).decode())

secret = pow(B, a, p)
print("Alice computed secret:", secret)

alice.close()
