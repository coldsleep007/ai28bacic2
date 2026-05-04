import socket

#创建socket对象

cli_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

cli_socket.close()

