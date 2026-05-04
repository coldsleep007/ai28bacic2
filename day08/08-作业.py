# """
# 理论题：
# 	1- 请列出进程跟线程的区别？
# 	进程：进程是操作系统进行资源分配和调度的最小单位，进程是运行中的程序，进程创建时，
# 	操作系统会为其分配内存空间，并创建进程控制块，块中保存着进程的属性信息。
#   线程: 线程是操作系统进行资源分配和调度的最小单位，一个进程中可以创建多个线程，
#   线程是进程进行资源分配和调度的最小单位，
# 	2- 请简述装饰器的作用和构成条件
#   装饰器的本质是一个闭包, 装饰器的作用是给被装饰的函数增加功能。
#   装饰器四大要素:有引用(内部函数使用外部函数的变量),有嵌套,有返回,有加强功能
# 编程题：
# 	并接受服务器端返回结果。

# 	第一题：使用套接字编程完成TCP客户端开发，连接服务器地址：192.168.108.88，
# 	端口号为8000，客户端主动向服务器端发送文本"hello，itheima"，
"""
import socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('192.168.108.88', 8000))
client_socket.send('hello，itheima'.encode(encoding='utf-8'))
recv_data_byte = client_socket.recv(1024)
recv_data = recv_data_byte.decode(encoding='utf-8')
print(f'客户端收到信息: {recv_data}')
client_socket.close()
"""


# 	第二题
# 		1、手动在当前项目根目录下创建singer.txt文件，内容如下：
# 			沉默是金，张国荣
# 			少女的祈祷，杨千嬅
# 			暗里着迷，刘德华
# 			难念的经，周华健
# with open('singer.txt', 'w', encoding='utf-8') as f:
#     f.write('沉默是金，张国荣\n')
#     f.write('少女的祈祷，杨千嬅\n')
#     f.write('暗里着迷，刘德华\n')
#     f.write('难念的经，周华健\n')
#     f.writelines('沉默是金，张国荣\n')
#     f.writelines('少女的祈祷，杨千嬅\n')
#     f.writelines('暗里着迷，刘德华\n')
#     f.writelines('难念的经，周华健\n')

# 		2、定义一个singer类(歌手类)，包含初始化init方法：
# 		成员属性: 歌曲名 歌手名字 成员方法：fans()：
# 		打印“XXX歌手的YYY歌曲持续打榜，粉丝为喜欢的歌手打call”
# 		XXX为对象的歌手名字，YYY为对象的歌曲名。
# 		3、在歌手类外面完成以下功能：
# 			1）通过程序逐行读取singer.txt文件内容，
# 			根据每行数据创建对应歌手对象并赋值，依次将歌手对象存入列表。
# 			2）遍历列表，获取元素并调用对象的fans方法


class Singer:
    def __init__(self, song, name):
        self.song = song
        self.name = name

    def fans(self):
        print(f'{self.name}歌手的{self.song}歌曲持续打榜，粉丝为喜欢的歌手打call')


if __name__ == '__main__':
    singer_list = []
    with open('singer.txt', 'r', encoding='utf8') as f:
        line = f.readline()
        for line in f:
            s = line.strip().split('，')  # 注意使用中文逗号
            singer_list.append(Singer(s[0], s[1]))
    for singer in singer_list:
        singer.fans()
