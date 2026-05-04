import time


def outer(old):
    def inner(*args, **kwargs):
        start = time.time()
        result = old(*args, **kwargs)
        end = time.time()
        print(f"函数运行耗时{round(end - start, 2)}")
        return result

    return inner


@outer
# 无参无返回
def fun1():
    total = 0
    for i in range(10):
        total += i
    print(total)


@outer
# 无参有返回
def fun2():
    total = 0
    for i in range(10):
        total += i
    return total


@outer
# 有参无返回
def fun3(a, b):
    total = 0
    for i in range(a, b):
        total += i
    print(total)


@outer
# 有参有返回
def fun4(a, b):
    total = 0
    for i in range(a, b):
        total += i
    return total


@outer
# 多参有返回
def fun5(a, b, c):
    total = 0
    for i in range(a, b, c):
        total += i
    return total


if __name__ == '__main__':
    fun1()
    a = fun2()
    print(a)
    fun3(1, 10)
    b = fun4(1, 10)
    print(b)
    c = fun5(1, 10, 2)
    print(c)
