import socket
import sys

# Create a TCP/IP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind the socket to the port
server_address = ('localhost', 10000)  # Server runs on localhost:10000
print(f"Starting up on {server_address[0]} port {server_address[1]}", file=sys.stderr)
sock.bind(server_address)

# Listen for incoming connections (max 1 queued client)
sock.listen(1)

while True:
    print("Waiting for a connection...", file=sys.stderr)
    connection, client_address = sock.accept()  # accept a client connection

    try:
        print(f"Connection from {client_address}", file=sys.stderr)

        # Keep receiving data until client disconnects
        while True:
            data = connection.recv(1024)  # read up to 1024 bytes
            if data:
                print(f"Received: {data.decode()}", file=sys.stderr)
                print("Sending data back to client", file=sys.stderr)
                connection.sendall(data)  # echo back
            else:
                print(f"Client {client_address} disconnected", file=sys.stderr)
                break

    finally:
        # Always close connection when done
        connection.close()
