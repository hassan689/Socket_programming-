# import socket
# server_host = "127.0.0.1"
# server_port = 5000
# my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# try:
#     my_socket.connect((server_host, server_port))
#     print("Connected to server successfully!")
# except ConnectionRefusedError:
#     print("Cannot connect to server. Make sure the server is running.")
#     exit()
# while True :
#    name = input("Enter the name of the student")
#    value =  input("Enter the int value ")
# #sending the data 
#    my_socket.sendall(name.encode())
#    response= my_socket.recv(2048) 
#    print(f"Reponse received form the user: {response}")
