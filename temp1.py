import socket
server_host = "127.0.0.1"
server_port = 5000
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((server_host, server_port))
server_socket.listen(1)
conn, addr = server_socket.accept()
print(f"This is the server address from where I am receving the data: { addr}")
while 1 :
    data = conn.recv(2048).decode()
    if not data :
        break
    print(f"the is the name of the student {data}")
    conn.sendall(f"Data: {data}".encode())
server_socket.close()