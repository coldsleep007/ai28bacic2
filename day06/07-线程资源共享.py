
import threading,time

my_list = []

def write():
    for i in range(10):
        my_list.append(i)
        print(f'add{i}')
    print(f'write函数:{my_list}')




def read():
    time.sleep(3)
    print(f'read函数:{my_list}')




if __name__=='__main__':
    t1 = threading.Thread(target=write)
    t2 = threading.Thread(target=read)
    t1.start()
    t2.start()