import socket


def server():
    # 创建一个socket对象
    # socket.AF_INET ip地址类型, socket.SOCK_STREAM 二进制流传输
    ser_skt = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # 绑定ip和端口
    ser_skt.bind(("127.0.0.1", 8888))
    # 监听端口
    ser_skt.listen(5)
    print("🤖服务器已启动，等待客户端连接...")
    # 参1: 负责和该客户端交互的 socket对象.
    # 参2: 客户端的ip地址信息.
    accept_scok, client_info = ser_skt.accept()  # 拆包
    print(f"🤖已连接客户端: {client_info}")

    while True:
        recv_bytes = accept_scok.recv(1024)
        if recv_bytes == "exit".encode(encoding='utf8'):
            print("🤖客户端已断开,客户未输入")
            break
        recv_msg = recv_bytes.decode(encoding='utf8')
        print(f"🤖收到客户端信息: {recv_msg}")
        data = input("🤖请输入: ")
        accept_scok.send(data.encode(encoding='utf8'))

    accept_scok.close()


if __name__ == '__main__':
    server()