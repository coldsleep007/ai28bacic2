
def print_info(fn_name):  # 一个装饰器只能有一个参数
    def inner(a, b):
        if fn_name.__name__ == 'add':
            print('正在努力计算加法中!')
        elif fn_name.__name__ == 'substract':
            print('正在努力计算减法中!')
        result = fn_name(a, b)
        return result
    return inner


@print_info
def add(a,b):
    result = a+b
    return result

@print_info
def substract(a,b):
    result = a-b
    return result


if __name__ =='__main__':
    print(add(1,2))

    print(substract(3,2))

    pass