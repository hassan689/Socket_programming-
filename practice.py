# # # # # this is the start of the connection 
# # # # import socket
# # # # server_host = "127.0.0.1"
# # # # server_port = 5000 
# # # # my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# # # # my_socket.connect((server_host , server_port))
# # # # data = 0
# # # # while 1 :
# # # #     print("What you want to send to the server")
# # # #     data = int(input("Enter any number That you want to send"))
# # # #     try:
# # # #         my_socket.sendall(data.bit_count(13))
# # # #         response = my_socket.recv(data.bit_count(13))
# # # #         print(f"Response : {response}" )
# # # #     except:
# # # #         print("Something went wrong buddy")















# # # import socket
# # # server_host = "127.0.0.1"
# # # server_port = 5000
# # # my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# # # try:
# # #     my_socket.connect((server_host, server_port))
# # #     print("Connected to server successfully!")
# # # except ConnectionRefusedError:
# # #     print("Cannot connect to server. Make sure the server is running.")
# # #     exit()

# # # while True:
# # #     data = input("Enter any number to send to the server (or 'exit' to quit): ")

# # #     if data.lower() == "exit":
# # #         print("Closing connection...")
# # #         my_socket.close()
# # #         break

# # #     try:
# # #         my_socket.sendall(data.encode())
# # #         response = my_socket.recv(1024).decode()
# # #         print(f"Response from server: {response}")
# # #     except Exception as e:
# # #         print(f"Something went wrong: {e}")
# # #         break





# # # students = ['Ali', 'Sara', 'Ahmed'] 
# # # defaults = {"subjects": ['Math', 'CS']} 
# # # result = dict.fromkeys(students, defaults) 
 
# # # print(result) 
# # # # {'Ali': {'subjects': ['Math', 'CS']}, 
# # # #  'Sara': {'subjects': ['Math', 'CS']}, 
# # # #  'Ahmed': {'subjects': ['Math', 'CS']}} 

# # numbers = [10, 4, 200, 1, 3, 2]
# # numbers.sort()
# # print(numbers)
# # result = [numbers[0]]

# # for i in range(1, len(numbers)):
# #     if numbers[i] == numbers[i - 1] + 1:
# #         result.append(numbers[i])
# #     else:
# #         break
# # print(result)
# def process_logs(user_list, find_data):
#     packet_logs = [
#     {'packet_id': 101, 'source_ip': '192.168.1.10', 'protocol': 'TCP', 'size_kb': 1.5, 'malicious': False},
#     {'packet_id': 102, 'source_ip': '192.168.1.11', 'protocol': 'UDP', 'size_kb': 7.0, 'malicious': True},
#     {'packet_id': 103, 'source_ip': '192.168.1.10', 'protocol': 'TCP', 'size_kb': 3.5, 'malicious': False},
# ]
#     # sample_list = []
#     # print("Enter the number of items")
#     # count1 = input("Enter teh count")
#     result_final = []
#     # for i in range(count1):
#     #     it = input(f"Enter the {i + 1 }th item value")
#     #     sample_list.append(it)
#     threshhold = float(input("Enter the threshold"))
#     for items in packet_logs:
#         if items['size_kb']  > threshhold and items['malicious'] ==  True:
#             result_final.append(items['source_ip'])
#     print(result_final)







#     print('How many addresses you want to add?')
#     count = int(input("Enter the count: "))

#     for i in range(count):
#         ip = input(f"Enter IP address {i+1}: ")
#         find_data.append(ip)

#     print("Addresses to find:", find_data)

#     total_kb = 0
#     result = []

#     for packet in user_list:
#         if packet['source_ip'] in find_data:
#             total_kb += packet['size_kb']
#             result.append(packet)

#     print("Matching packets:", result)
#     print("Total data size (KB):", total_kb)



# packet_logs = [
#     {'packet_id': 101, 'source_ip': '192.168.1.10', 'protocol': 'TCP',  'size_kb': 1.5,  'malicious': False},
#     {'packet_id': 102, 'source_ip': '192.168.1.11', 'protocol': 'UDP',  'size_kb': 0.8,  'malicious': False},
#     {'packet_id': 103, 'source_ip': '10.0.0.5',     'protocol': 'ICMP', 'size_kb': 0.2,  'malicious': True},
#     {'packet_id': 104, 'source_ip': '172.16.0.2',   'protocol': 'TCP',  'size_kb': 3.1,  'malicious': False},
#     {'packet_id': 105, 'source_ip': '192.168.1.15', 'protocol': 'UDP',  'size_kb': 5.7,  'malicious': True},
#     {'packet_id': 106, 'source_ip': '10.0.0.8',     'protocol': 'TCP',  'size_kb': 2.4,  'malicious': False},
#     {'packet_id': 107, 'source_ip': '192.168.2.3',  'protocol': 'ICMP', 'size_kb': 0.5,  'malicious': False},
#     {'packet_id': 108, 'source_ip': '172.16.0.9',   'protocol': 'TCP',  'size_kb': 6.3,  'malicious': True},
#     {'packet_id': 109, 'source_ip': '10.0.1.12',    'protocol': 'UDP',  'size_kb': 4.2,  'malicious': False},
#     {'packet_id': 110, 'source_ip': '192.168.1.20', 'protocol': 'TCP',  'size_kb': 8.1,  'malicious': True}
# ]
# usser_list = []
# process_logs(usser_list , packet_logs)