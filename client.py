import socket

HOST = '127.0.0.1'
PORT = 65432

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

message = str(input("Masukan pesan untuk server: "))
client_socket.sendall(str(message).encode('utf-8'))

data = client_socket.recv(1024).decode('utf-8')
print(f'Menerima balasan dari Server: {data}')

client_socket.close() 