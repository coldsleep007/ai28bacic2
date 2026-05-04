#一边写代码,一边听音乐
"""
步骤:
导包  import threading
创建线程对象,关联函数 t1= threading.Thread(targe = '目标函数名')
开启线程  t1.start()
"""

import threading
import time


def write():
    for i in range(10):
        print(f'正在敲代码')
        time.sleep(0.2)


def read():
    for i in range(10):
        print(f'正在读______')
        time.sleep(0.2)

if __name__ == '__main__':
    t1= threading.Thread(target=write)
    t2= threading.Thread(target=read)
    t1.start()
    t2.start()
    pass