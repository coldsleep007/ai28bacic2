# 0. 导包
import multiprocessing, time
import os


# 1. 定义函数, 表示: 敲代码.
def coding(name, num):
    for i in range(num):
        print(f'{name} 正在敲第 {i} 遍代码...')
        time.sleep(0.1)
        print(f'p1进程的ID为:{os.getpid()},{multiprocessing.current_process().pid}')
        print(f'他的父进程id:{os.getppid()}')
# 2. 定义函数, 表示: 听音乐.
def music(name, count):
    for i in range(count):
        print(f'{name} 正在听第 {i} 首音乐...')
        time.sleep(0.1)
        print(f'p2进程的ID为:{os.getpid()},{multiprocessing.current_process().pid}')
        print(f'他的父进程id:{os.getppid()}')

if __name__ =='__main__':
    p1 = multiprocessing.Process(target=coding,name='写代码',args=('小明',10))
    p2 = multiprocessing.Process(target=music, name='听音乐',kwargs={'count':7,'name':'小红'})
    p1.start()
    p2.start()
