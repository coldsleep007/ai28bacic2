import multiprocessing
import time


def sing():
    for i in range(10):
        time.sleep(0.5)
        current_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        print(f"正在唱歌...,{current_time}")



def dance():
    for i in range(10):
        time.sleep(0.5)
        current_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        print(f"正在跳舞...,{current_time}")



if __name__ == '__main__':
    # 穿函数名称
    p1 = multiprocessing.Process(target=sing)
    p2 = multiprocessing.Process(target=dance)

    # 启动子进程
    p1.start()
    p2.start()
    time.sleep(10)
    current_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    print(f"主进程执行结束,{current_time}")
