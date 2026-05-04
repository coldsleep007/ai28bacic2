import threading
import time

def dance(a):
    for i in range(a):
        # 使用 strftime 格式化时间为 "年-月-日 时:分:秒"
        current_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        print(f"I'm dancing,{current_time}")
        time.sleep(1)


def sing(start, end, step):
    for i in range(start, end, step):
        current_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        print(f"I'm singing,{current_time}")

        time.sleep(1)


if __name__ == '__main__':
    t1 = threading.Thread(target=dance, args=(10,))
    t2 = threading.Thread(target=sing, kwargs={'start': 1, 'end': 10, 'step': 2})
    t1.daemon = True
    t2.daemon = True
    t1.start()
    t2.start()
    time.sleep(5)
    current_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    print(f'主进程中的主线程执行到这个地方了,{current_time}')