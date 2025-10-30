import socket
port ='5000'
def find(book_name):
    file = open("sample3.txt" , "r")
    data = file.read()
    if data.find(book_name) :
        return True
    else:
        return False
server_address = '127.0.0.1'
my_new_socket = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
my_new_socket.bind((server_address , port))
my_new_socket.listen(1)
connection, client_address = my_new_socket.accept()
while 1 :
    data=connection.recv(2048).decode()
    if not data:
        print("There is nothing in the string")
    if find(data):
        connection.sendall("Book is found message from the server".encode())
