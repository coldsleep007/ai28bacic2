# import time
#
#
# def outer(old):
#     def inner():
#         start = time.time()
#         old()
#         end = time.time()
#         print('函数运行耗时:' % (end - start))
#
#     return inner
#
#
# def my_count():
#     s = 0
#     for i in range(1000001):
#         s += i
#     print(s)
#
#
# if __name__ == '__main__':
#     my_count = outer(my_count)
#     my_count()
#
# 已知以下函数返回一个字符串helloworld, 使用装饰器实现对这个字符串添加后缀.txt
#
# >def content():
# >return "helloworld"
"""
def outer(fn):
    def inner():
        return fn() + ".txt"
    return inner


@ outer
def content():
    return "helloworld"


if __name__ == '__main__':
    print(content())
    """


def outer(fn):
    def inner(*args):
        print(f'共有{len(args)}个参数')

    return inner


@outer
def func(*args):
    return sum(args)


if __name__ == '__main__':
    print(func(1,2,3,4,5))
