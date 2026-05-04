#使用多进程模拟一边写代码,一边听音乐
'''
1.导包
2.创建进程对象 p1 = multiprocessing.Process(target=目标函数名)
3.p1.start()开启进程
'''

import time
import multiprocessing
def coding():
    for i in range(10):
        print(f'敲代码...{i}')
        time.sleep(0.1)

# 2. 定义函数, 表示: 听音乐.
def music():
    for i in range(10):
        print(f'听音乐--------{i}')
        time.sleep(0.1)


# 3. 测试代码
if __name__ == '__main__':
    # 单线程: 前边不执行结束, 后续代码无法执行.
    # coding()
    # music()

    # 多线程(多进程): 代码演示.
    # 4. 创建进程类对象, 关联: 要执行的函数.
    p1 = multiprocessing.Process(target=coding)        # 创建进程1, 关联: coding函数
    p2 = multiprocessing.Process(target=music)         # 创建进程2, 关联: music函数
    p1.start()
    p2.start()