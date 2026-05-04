import socket


# 连接服务器并发送消息
def send_message(message):
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(("localhost", 8000))
    client_socket.sendall(message.encode())
    client_socket.close()


# 发送几条测试消息
send_message("Hello, world!")
send_message("How are you?")
send_message("Goodbye!")