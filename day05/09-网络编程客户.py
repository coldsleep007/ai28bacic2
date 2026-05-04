import socket


def client():
    # 创建一个socket对象
    # socket.AF_INET ip地址类型, socket.SOCK_STREAM 二进制流传输
    cl_skt = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # 建立连接 地址,端口号以元祖方式
    cl_skt.connect(("127.0.0.1", 8888))
    while True:
        # 交换数据 数据要以二进制传输
        data = input("🧑🏻‍🎤请输入: ")
        if data == "exit":
            cl_skt.send(data.encode(encoding='utf8'))
            break
        cl_skt.send(data.encode(encoding='utf8'))
        # 接收结果单次最大接收字节数
        data = cl_skt.recv(1024)
        print(f"接收结果🧑🏻‍🎓: {data.decode(encoding='utf8')}")


if __name__ == '__main__':
    client()