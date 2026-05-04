#例如，创建一个socket对象服务器端，并向客户端发送消息内容Welcome to study socket!

import socket
#1.IPV4 2.流传输
server_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server_socket.bind(('127.0.0.1',12306))
server_socket.listen(5)

#_________________________和客户端交互
while True:
    # 参1: 负责和该客户端交互的 socket对象.
    # 参2: 客户端的ip地址信息.
    accept_scok, client_info = server_socket.accept()  # 拆包
    accept_scok.send(b'Welcome to study socket!')
    # 6. 接收客户端的回执信息.1024字节 超过收不到
    recv_data_byte = accept_scok.recv(1024)
    recv_data = recv_data_byte.decode(encoding='utf-8')
    print(f'服务器端收到回执信息: {recv_data}')

    # 7. 释放资源.
    accept_scok.close()

#端口号重用
# 8. 设置立即释放端口号.
# 参1: 代表当前的socket对象, 即: server_socket
# 参2: 选项, reuse address, 重用地址(是否立即释放端口号)
# 参3: 选项值, True(正确), False(错误)
#server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, True)