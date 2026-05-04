import time


def outer_fn_3(old_fn):
    def inner_fn_3(*args, **kwargs):
        result = old_fn(*args, **kwargs)
        print("函数运行完成222")
        return result

    return inner_fn_3


def outer_fn_2(old_fn):
    def inner_fn_2(*args, **kwargs):
        result = old_fn(*args, **kwargs)
        print("函数运行完成111")
        return result

    return inner_fn_2


def outer_fn_1(old_fn):
    def inner_fn_1(*args, **kwargs):
        start = time.time()
        result = old_fn(*args, **kwargs)
        end = time.time()
        print(f"函数运行耗时{end - start}")
        return result

    return inner_fn_1


@outer_fn_3
@outer_fn_2
@outer_fn_1
def my_add(start, end):
    total_sum = 0
    for i in range(start, end):
        total_sum += i
    return total_sum


if __name__ == '__main__':
    print(my_add(0, 1000000))
