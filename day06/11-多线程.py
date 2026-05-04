import threading
import time
list1 = []

def dance():
    for i in range(5):
        print("I'm dancing")
        list1.append(i)
        time.sleep(1)
        print(list1)


def sing():
    for i in range(5):
        print("I'm singing")
        list1.append(i)
        time.sleep(1)
        print(list1)


if __name__ == '__main__':
    print(list1)
    t1 = threading.Thread(target=dance)
    t2 = threading.Thread(target=sing)
    t1.start()
    t2.start()
    print(list1)
    print('主进程中的主线程执行到这个地方了')