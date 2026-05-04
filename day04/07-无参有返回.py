#定义原函数无参无返回
"""
细节:
    装饰器的内部函数 格式必须和 (要被装饰的)原函数 格式保持一致, 即: 要么都是无参无返回, 要么都是无参有返回......
"""
#定义装饰器,内部函数结构=原函数(要被装饰的函数)结构
def print_info(fn_name):
    """
    :param fn_name:
    :return: 装饰后的原函数
    """
    def inner():
        print('正在计算')
        sum = fn_name()
        return sum
    return inner

#定义原函数无参无返回
#@print_info
def get_sum():
    a = 10
    b = 20
    sum = a+b
    #print('结果:%d'%sum)
    return sum

if __name__ =='__main__':
    a = print_info(get_sum)

    a()
   # print(get_sum())