# Server Side Code
import socket
import threading
HOST = '127.0.0.1'
PORT = 5000
lock = threading.Lock()
def load_voters():
    voters = {}
    try:
        with open("Voters_List.txt", "r") as f:
            for line in f:
                name, cnic = line.strip().split('/')
                voters[cnic] = name
    except FileNotFoundError:
        print("Error: 'Voters_List.txt' file not found. Please make sure the file exists in the working directory.")
        exit(1)
    return voters
def has_voted(cnic):
    try:
        with open("Votes.txt", "r") as f:
            for line in f:
                if cnic in line:
                    return True
    except FileNotFoundError:
        return False
    return False
def record_vote(name, cnic, symbol):
    with lock:
        with open("Votes.txt", "a") as f:
            f.write(f"{name}/{cnic} -> {symbol}  ")
def get_candidates():
    with open("Candidates_List.txt", "r") as f:
        return f.read()
def handle_client(conn, addr, voters):
    try:
        data = conn.recv(1024).decode()
        if not data:
            conn.close()
            return
        name, cnic = data.split('/')
        if cnic not in voters or voters[cnic] != name:
            conn.sendall("Authentication failed! Invalid name or CNIC.".encode())
            conn.close()
            return
        if has_voted(cnic):
            conn.sendall("You have already voted.".encode())
            conn.close()
            return
        conn.sendall(f"Welcome {name}! You are verified.  ".encode())
        candidates = get_candidates()
        conn.sendall(candidates.encode())
        symbol = conn.recv(1024).decode().strip()
        record_vote(name, cnic, symbol)
        conn.sendall("Your vote has been recorded successfully. ".encode())
    except:
        pass
    finally:
        conn.close()
def main():
    voters = load_voters()
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)
    while True:
        conn, addr = server_socket.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr, voters))
        thread.start()
if __name__ == "__main__":
    main()