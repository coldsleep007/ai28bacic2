# 统计每个函数的运行耗时
import time


def outer(old):
    def inner():
        start = time.time()
        old()
        end = time.time()
        print(end - start)
    return inner


@outer
def my_sum():
    total = 0
    for i in range(100000001):
        total += i
    print(total)


if __name__ == '__main__':
    my_sum()







