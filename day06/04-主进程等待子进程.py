import multiprocessing
import time


#创建一个子进程,执行大约2秒.二主进程要2秒


def work():
    for i in range(10):
        print(f'第{i}天上班')
        time.sleep(0.2)

if __name__ == '__main__':
    p1 = multiprocessing.Process(target=work)
    p1.start()

    print('main进程执行结束')