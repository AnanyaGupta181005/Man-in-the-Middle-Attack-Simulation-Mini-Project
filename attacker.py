import socket
import random

LISTEN_HOST = '0.0.0.0'
LISTEN_PORT = 8000

BOB_HOST = '192.168.1.10'  # Bob IP
BOB_PORT = 9000

p = 23
g = 5

m1 = random.randint(1, 20)
m2 = random.randint(1, 20)

M1 = pow(g, m1, p)
M2 = pow(g, m2, p)

attacker = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
attacker.bind((LISTEN_HOST, LISTEN_PORT))
attacker.listen(1)

print("Attacker listening on port 8000...")

alice_conn, addr = attacker.accept()
print("Alice connected:", addr)

bob_conn = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
bob_conn.connect((BOB_HOST, BOB_PORT))

A = int(alice_conn.recv(1024).decode())
print("Intercepted Alice public key:", A)

bob_conn.sendall(str(M1).encode())

B = int(bob_conn.recv(1024).decode())
print("Intercepted Bob public key:", B)

alice_conn.sendall(str(M2).encode())

secret_with_alice = pow(A, m2, p)
secret_with_bob = pow(B, m1, p)

print("Attacker secret with Alice:", secret_with_alice)
print("Attacker secret with Bob:", secret_with_bob)

alice_conn.close()
bob_conn.close()
