import multiprocessing
import time

my_list = []

def write():
    for i in range(1,6):
        my_list.append(i)
        print(f'add:{i}')
    print(f'write函数结果:{my_list}')

def read():
    time.sleep(3)
    print(f'read函数结果:{my_list}')

if __name__ =='__main__':
    p1  = multiprocessing.Process(target=write)
    p2  = multiprocessing.Process(target=read)

    p1.start()
    p2.start()