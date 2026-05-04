import time, threading


def dance():
    for i in range(7):
        print(f"I'm dancing...,线程信息{threading.current_thread()}")
        time.sleep(1)


if __name__ == '__main__':
    t = threading.Thread(target=dance)

    t.daemon = True
    t.start()
    time.sleep(5)
    print('主线程结束了')