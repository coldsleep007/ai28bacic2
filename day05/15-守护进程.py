import multiprocessing
import time
import os


def sing(a):
    for i in range(a):
        time.sleep(0.5)
        print(f"正在唱歌...{i},进程编号:{os.getpid()},父进程编号:{os.getppid()}")


def dance(start, end, step):
    for i in range(start, end, step):
        time.sleep(0.5)
        print(f"正在跳舞...{i},进程编号:{os.getpid()},父进程编号:{os.getppid()}")


if __name__ == '__main__':
    # 穿函数名称 args根据元组拆包按顺序给赋值,kwargs根据字典拆包按名称给赋值
    p1 = multiprocessing.Process(target=sing, args=(50,))
    p2 = multiprocessing.Process(target=dance, kwargs={'start': 1, 'end': 50, 'step': 2})

    # 启动子进程
    p1.start()
    p2.start()
    p1.daemon = True
    p2.daemon = True
    print(f'主进程执行结束,主进程编号:{os.getpid()}')