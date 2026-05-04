import threading
import time

# 1- 创建锁对象
lock = threading.Lock()

# 全局变量
my_sum = 0


def fn1():
    for i in range(1000001):
        global my_sum
        # 2- 加锁
        lock.acquire()
        my_sum = my_sum + i
        # 3- 释放锁
        lock.release()

    print("fn1的累加结果是：", my_sum)


def fn2():
    for i in range(1000001):
        global my_sum
        # 2- 加锁
        lock.acquire()
        my_sum = my_sum + i
        # 3- 释放锁
        lock.release()
    print("fn2的累加结果是：", my_sum)


if __name__ == '__main__':
    # 创建子线程
    fn1_thread = threading.Thread(target=fn1)
    fn2_thread = threading.Thread(target=fn2)

    # 启动多线程
    fn1_thread.start()
    fn2_thread.start()

    # 最终累加结果
    time.sleep(5)
    print("最终累加结果：", my_sum)
