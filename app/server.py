import os, socket, hashlib, secrets, string, time

HOST = "0.0.0.0"
PORT = 9000
DATA_DIR = "/serverdata"
os.makedirs(DATA_DIR, exist_ok=True)

# make 1KB random text
alphabet = string.ascii_letters + string.digits
content = "".join(secrets.choice(alphabet) for _ in range(1024)).encode()
fname = "random.txt"
path = os.path.join(DATA_DIR, fname)
with open(path, "wb") as f:
    f.write(content)

checksum = hashlib.sha256(content).hexdigest()
size = len(content)
print(f"[server] ready: {fname} {size}B sha256={checksum}")

# tiny TCP server: send a simple header + raw bytes
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen(5)
    print(f"[server] listening on {HOST}:{PORT}")
    while True:
        conn, addr = s.accept()
        with conn:
            print(f"[server] client: {addr}")
            header = f"FILENAME:{fname}\nCHECKSUM:{checksum}\nSIZE:{size}\n\n".encode()
            conn.sendall(header)
            conn.sendall(content)
        time.sleep(0.05)

