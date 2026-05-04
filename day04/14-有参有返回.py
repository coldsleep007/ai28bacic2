import time


# 定义装饰器：原始函数需要参数的情况
# 总结：原始函数需要的参数是怎么样的，你就在装饰器内层函数形参上对应的对应形参即可
# 装饰器的参数与原始函数的参数个数一致,但没有干系
def outer_fn(old_fn):
    def inner_fn(arg1, arg2):
        # 增强代码
        start = time.time()

        # 执行原始的函数
        result = old_fn(arg1, arg2)

        # 增强代码
        diff = time.time() - start
        print(f"函数的运行耗时：{diff}")
        return result
    return inner_fn


@outer_fn
def my_sum(start, end):
    total_sum = 0
    for i in range(start, end):
        # total_sum = i + total_sum
        total_sum += i
    return total_sum


if __name__ == '__main__':
    a = my_sum(0, 10)
    print(a)
    b = my_sum(0, 1000000)
    print(b)
