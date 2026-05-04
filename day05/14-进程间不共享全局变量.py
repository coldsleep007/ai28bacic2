import multiprocessing
import time


list1 = []


def sing():
    for i in range(10):
        if i % 2 == 0:
            list1.append(i)
            print(list1)


def dance():
    for i in range(10):
        if i % 2 != 0:
            list1.append(i)
            print(list1)


if __name__ == '__main__':
    # 穿函数名称
    p1 = multiprocessing.Process(target=sing)
    p2 = multiprocessing.Process(target=dance)

    # 启动子进程
    p1.start()
    p2.start()

    time.sleep(3)
    print(list1)