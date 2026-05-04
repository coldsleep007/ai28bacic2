def print_info(get_sum):
    def inner(*args, **kwargs):
        print('正在努力计算中')
        sum = get_sum(*args, **kwargs)
        return sum

    return inner


@print_info
def get_sum(*args, **kwargs):
    sum = 0
    for i in args:
        sum += i
    for i in kwargs.values():
        sum += i
    return sum


if __name__ == '__main__':
    print(get_sum(1, 2, 3, a=1, b=2))
