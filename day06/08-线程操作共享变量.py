import threading
mutex = threading.Lock()
g_num = 0

def get_sum1():
    mutex.acquire()
    global g_num
    for i in range(1000000):
        g_num+=1
    mutex.release()
    print(f'get_sum1累加后:{g_num}')

def get_sum2():
    mutex.acquire()
    global g_num
    for i in range(1000000):
        g_num+=1
    mutex.release()
    print(f'get_sum2累加后:{g_num}')


if __name__ =='__main__':
    t1 = threading.Thread(target=get_sum1)
    t2 = threading.Thread(target=get_sum2)
    t1.start()
    t2.start()