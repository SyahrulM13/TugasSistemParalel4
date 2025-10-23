import socket

HOST = '127.0.0.1'
PORT = 65432

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen()

print(f'Server listening on {HOST}:{PORT}, menunggu koneksi...')

conn, addr = server_socket.accept()
print(f'Terkoneksi dengan Client: {addr}')

data = conn.recv(1024).decode('utf-8')
print(f'Menerima pesan dari Client: {data}')

reply = 'Pesan diterima oleh Server.'
conn.sendall(reply.encode('utf-8'))

conn.close()
server_socket.close()
print('Koneksi ditutup.') 