import threading
import time


#创建一个子进程,执行大约2秒.二主进程要2秒


def work():
    for i in range(10):
        print(f'第{i}天上班')
        time.sleep(0.2)

if __name__ == '__main__':
    p1 = threading.Thread(target=work,daemon=True)
    p1.setDaemon(True)
    p1.start()
    time.sleep(1)

    print('main进程执行结束')