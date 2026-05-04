import socket

client_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client_socket.connect(('192.168.108.88',8000))
client_socket.send('hello，itheima'.encode(encoding='utf-8'))
recv_data_byte = client_socket.recv(1024)
recv_data = recv_data_byte.decode(encoding='utf-8')
print(f'客户端收到信息: {recv_data}')
client_socket.close()