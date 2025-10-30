import socket
port =5000
def menu():
    print("View all books 1")
    print("Borrow a book 2")
    print("Check availablity 3")
server_address = '127.0.0.1'
my_new_socket = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
try :
    print("Connecting with the Lib server ")
    my_new_socket.connect((server_address , port))
except ConnectionError:
    print("There is an error to connect with the server")
    exit()
try :
    file = open("sample.txt" , 'r')
    book_data = file.read()
    print("")
except ImportError :
    print("There is an error in opening the file")
while 1 :
    menu()
    Book_name = input("Enter the Command").split()
    my_new_socket.sendall(Book_name.encode())
    response_fromserver= my_new_socket.recv(2048)
    if response_fromserver == 'exist' :
        print("Book is in the lib")
    else:
        print("Book is not in the lib")

