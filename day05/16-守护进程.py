import multiprocessing
import time


def sing():
    for i in range(100):
        time.sleep(0.5)
        print("正在唱歌...")


def dance():
    for i in range(100):
        time.sleep(0.5)
        print("正在跳舞...")


if __name__ == '__main__':
    # 穿函数名称
    p1 = multiprocessing.Process(target=sing)
    p2 = multiprocessing.Process(target=dance)
    p1.daemon = True  # 设置为守护进程
    p2.daemon = True
    # 启动子进程
    p1.start()
    p2.start()

    time.sleep(3)
    print('主进程执行结束')