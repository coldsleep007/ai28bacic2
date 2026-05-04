import socket
import threading


# 定义一个处理客户端连接和消息的线程函数
def client_thread(conn, addr):
    while True:
        data = conn.recv(1024).decode()
        if not data:
            break
        print(f"收到来自 {addr} 的消息：{data}")

    conn.close()
    print(f"{addr} 的连接已关闭")


# 创建一个套接字并监听端口
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("localhost", 8000))
server_socket.listen(5)

print("服务器已启动，等待客户端连接...")

# 接受客户端连接并创建线程处理
while True:
    conn, addr = server_socket.accept()
    print(f"新的客户端连接：{addr}")
    thread = threading.Thread(target=client_thread, args=(conn, addr))
    thread.start()
