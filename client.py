import socket
import os

SERVER_HOST = '127.0.0.1'
SERVER_PORT = 5000
BUFFER_SIZE = 4096

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((SERVER_HOST, SERVER_PORT))

while True:
    command = input("Enter command (UPLOAD filename / DOWNLOAD filename / LIST / EXIT): ")
    client.send(command.encode())

    if command.startswith("UPLOAD"):
        filename = command.split()[1]
        if os.path.exists(filename):
            with open(filename, 'rb') as f:
                client.send(f.read())
        else:
            print("File does not exist.")

    elif command.startswith("DOWNLOAD"):
        data = client.recv(BUFFER_SIZE)
        filename = command.split()[1]
        with open(filename, 'wb') as f:
            f.write(data)
        print("Download complete.")

    elif command == "LIST":
        files = client.recv(BUFFER_SIZE).decode()
        print("Available files:\n", files)

    elif command == "EXIT":
        break

client.close()
