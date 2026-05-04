
def logging(flag):
    def print_info(fn_name):   #一个装饰器只能有一个参数
        def inner(a, b):
            if flag == '+':
                print('正在努力计算加法中!')
            elif flag == '-':
                print('正在努力计算减法中!')
            result = fn_name(a, b)
            return result
        return inner
    return print_info


@logging('+')
def add(a,b):
    result = a+b
    return result

@logging('-')
def substract(a,b):
    result = a-b
    return result


if __name__ =='__main__':
    print(add(1,2))

    print(substract(3,2))

    pass