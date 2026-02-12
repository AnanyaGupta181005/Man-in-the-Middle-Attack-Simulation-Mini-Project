# Diffie-Hellman Man-in-the-Middle Attack Simulation  
### Computer Networks & Cryptography Mini Project

---

## 📌 Project Objective

This project demonstrates a Man-in-the-Middle (MITM) attack during the Diffie-Hellman key exchange using Python socket programming.

The objective is to show how lack of authentication in Diffie-Hellman allows an attacker to intercept and replace public keys, resulting in both communicating parties unknowingly sharing secrets with the attacker instead of each other.

---

## 🧠 Background Concept

Diffie-Hellman enables two parties to establish a shared secret over an insecure channel.

However, it does not authenticate the communicating parties.

If an attacker intercepts the public key exchange:
- Alice sends public key → Attacker intercepts
- Attacker sends fake key to Bob
- Bob sends public key → Attacker intercepts
- Attacker sends fake key to Alice

Result:
- Alice shares secret with Attacker
- Bob shares secret with Attacker
- Alice and Bob do NOT share the same secret

This is a successful Man-in-the-Middle attack.

---

## 🖥️ Project Structure

MIM SIMULATION/
│
├── alice.py
├── bob.py
├── attacker.py
└── README.md


---

## 🌐 Network Setup (Three-Laptop Configuration)

All three laptops must be connected to the same Wi-Fi or LAN network.

Example setup:

| Device        | Role      | Example IP Address   |
|--------------|-----------|----------------------|
| Laptop 1     | Bob       | 192.168.1.10         |
| Laptop 2     | Attacker  | 192.168.1.20         |
| Laptop 3     | Alice     | 192.168.1.30         |

To find your IP address:

### Windows:
ipconfig
### Linux/Mac:
ifconfig

or
ip a


Use the IPv4 address shown under your active network adapter.

---

## ⚙️ Configuration Before Running

### 1️⃣ On Bob’s Laptop

In `bob.py`:

HOST = '0.0.0.0'
PORT = 9000


Explanation:
- `0.0.0.0` allows Bob to accept connections from any device on the LAN.
- Bob listens for incoming connections on port 9000.

Ensure firewall allows port 9000.

---

### 2️⃣ On Attacker’s Laptop

In `attacker.py`:


Explanation:
- `0.0.0.0` allows Bob to accept connections from any device on the LAN.
- Bob listens for incoming connections on port 9000.

Ensure firewall allows port 9000.

---

### 2️⃣ On Attacker’s Laptop

In `attacker.py`:

LISTEN_HOST = '0.0.0.0'
LISTEN_PORT = 8000

BOB_HOST = '192.168.1.10' # Replace with Bob's actual IP
BOB_PORT = 9000


Explanation:
- Attacker listens for Alice on port 8000.
- Attacker connects to Bob using Bob’s IP address.

Ensure firewall allows port 8000.

---

### 3️⃣ On Alice’s Laptop

In `alice.py`:

HOST = '192.168.1.20' # Replace with Attacker's IP
PORT = 8000


Explanation:
- Alice connects to attacker (believing it is Bob).
- All communication flows through attacker.

---

## ▶️ Execution Order

Run in the following order:

### Step 1 – On Bob
python bob.py
### Step 2 – On Attacker
python attacker.py
### Step 3 – On Alice
python alice.py

---

## 🔎 Expected Output

After execution:

- Alice computes a shared secret.
- Bob computes a shared secret.
- The secrets are NOT equal.
- The attacker computes two secrets:
  - One matching Alice
  - One matching Bob

This proves successful interception and key substitution.

---

## 🔬 How the Network Communication Works

1. Alice initiates a TCP connection to the attacker.
2. The attacker accepts Alice’s connection.
3. The attacker creates a second TCP connection to Bob.
4. Two independent TCP channels now exist:
   - Alice ↔ Attacker
   - Attacker ↔ Bob
5. The attacker intercepts and replaces public keys during exchange.

The attacker effectively behaves as:
- A server to Alice
- A client to Bob

---

## 🔐 Why the Attack Works

Diffie-Hellman ensures confidentiality but does not verify identity.

Since public keys are not authenticated:
- They can be replaced.
- No error is detected.

---

## 🛡️ Prevention Mechanisms

Real-world systems prevent MITM using:

- Digital Signatures
- Public Key Infrastructure (PKI)
- Certificates
- TLS (HTTPS)
- Authenticated Key Exchange protocols

---

## 🧪 Single-Laptop Testing (Optional)

This project can also be tested on one laptop by:

- Running three terminal windows
- Using `127.0.0.1` instead of LAN IP addresses
- Keeping ports unchanged

---

## 📚 Educational Purpose

This implementation is strictly for academic laboratory demonstration in:

- Computer Networks
- Cryptography
- Information Security

It demonstrates the importance of authentication in secure key exchange protocols.

---

## 👩‍💻 Author

Ananya Gupta  
B.Tech Computer Science  
Computer Networks & Cryptography Lab
