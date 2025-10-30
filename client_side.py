import socket
server_host = "127.0.0.1"
server_port = 5000 
def main():
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((server_host, server_port))
        Voter_name = input("Enter your Name  : ").strip()
        Voter_cnic = input("Enter the CNIC : ").strip()
        client_socket.sendall(f"{Voter_name}/{Voter_cnic}".encode())
        response = client_socket.recv(1024).decode()
        print(response)
        if "failed" in response or "already voted" in response:
            client_socket.close()
            return
        candidates = client_socket.recv(2048).decode()
        print("Candidates:\n" + candidates)
        vote = input("Enter your vote (symbol): ").strip()
        client_socket.sendall(vote.encode())
        confirmation = client_socket.recv(1024).decode()
        print(confirmation)
    except:
        pass
    finally:
        client_socket.close()

if __name__ == "__main__":
    main()