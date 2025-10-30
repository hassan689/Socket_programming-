import socket
import sys

# Create a TCP/IP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_address = ('localhost', 10000)
print(f"Connecting to {server_address[0]} port {server_address[1]}")
sock.connect(server_address)

try:
    # Send messages until user quits
    while True:
        message = input("Enter message (or 'quit' to exit): ")
        if message.lower() == "quit":
            break

        # Send data
        sock.sendall(message.encode())
        

        # Wait for response
        data = sock.recv(16)
        print(f"Server replied: {data.decode()}")

finally:
    print("Closing connection")
    sock.close()
