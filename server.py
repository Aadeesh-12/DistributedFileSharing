import socket
import threading
import os

SERVER_HOST = '127.0.0.1'
SERVER_PORT = 5000
BUFFER_SIZE = 4096
FILES_DIR = "shared_files"

# Dictionary to store available files and their owners
file_registry = {}

def handle_client(client_socket):
    while True:
        msg = client_socket.recv(BUFFER_SIZE).decode()
        if msg.startswith("UPLOAD"):
            filename = msg.split()[1]
            with open(os.path.join(FILES_DIR, filename), 'wb') as f:
                data = client_socket.recv(BUFFER_SIZE)
                f.write(data)
            file_registry[filename] = client_socket.getpeername()
            client_socket.send("Upload successful.".encode())

        elif msg.startswith("DOWNLOAD"):
            filename = msg.split()[1]
            if filename in file_registry:
                with open(os.path.join(FILES_DIR, filename), 'rb') as f:
                    client_socket.send(f.read())
            else:
                client_socket.send("File not found.".encode())

        elif msg == "LIST":
            files = "\n".join(file_registry.keys())
            client_socket.send(files.encode())

        elif msg == "EXIT":
            break

    client_socket.close()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((SERVER_HOST, SERVER_PORT))
server.listen(5)
print(f"[*] Listening on {SERVER_HOST}:{SERVER_PORT}")

while True:
    client_sock, addr = server.accept()
    print(f"[+] {addr} connected.")
    client_thread = threading.Thread(target=handle_client, args=(client_sock,))
    client_thread.start()
