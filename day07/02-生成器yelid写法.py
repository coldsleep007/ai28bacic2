"""
只要在def函数中,看到了yield关键字,他就是生成器
yeild关键字作用:临时存储所有的数据,并放在生成器中,调用函数式,会返回1个生成器对象
"""

def get_list():
    my_list = []
    for i in range(1,6):
        my_list.append(i)
    return my_list

def get_generator():

    for i in range(1,6):
        yield i  #把每个i的值都放到生成器中,函数结束后,会返回生成器对象




if __name__ =='__main__':
    list1 = get_list()
    print(list1)
    print(type(list1))

    my_g = get_generator()
    print(my_g)
    print(my_g)
    print(type(my_g))
    print(next(my_g))
    print(next(my_g))
    print(next(my_g))
    print(next(my_g))

    for i in my_g:
        print(i)
    pass