import socket
import random

HOST = '0.0.0.0'
PORT = 9000

p = 23
g = 5

# Bob private key
b = random.randint(1, 20)
B = pow(g, b, p)

bob = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
bob.bind((HOST, PORT))
bob.listen(1)

print("Bob listening...")

conn, addr = bob.accept()
print("Connected by:", addr)

# Receive Alice public key (actually from attacker)
A = int(conn.recv(1024).decode())
print("Bob received public key:", A)

# Send Bob public key
conn.sendall(str(B).encode())

# Compute shared secret
secret = pow(A, b, p)
print("Bob's computed secret:", secret)

conn.close()
