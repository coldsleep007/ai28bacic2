# 案例: 演示 yield关键字方式, 获取生成器.

# 需求: 自定义 get_generator()函数, 获取 包括: 1 ~ 5之间的整数 生成器.
# 1. 定义函数.
def get_generator():
    """
    用于演示 yield关键字的用法
    :return: 生成器对象.
    """
    # 思路1: 自定义列表, 添加指定元素, 并返回.
    # my_list = []
    # for i in range(1, 6):
    #     my_list.append(i)
    # return my_list

    # 思路2: yield写法, 即: 如下的代码, 效果同上.
    for i in range(1, 6):
        yield i     # yield会记录每个生成的数据, 然后逐个的放到生成器对象中, 最终返回生成器对象.


# 在main中测试.
if __name__ == '__main__':
    # 2. 调用函数, 获取生成器对象.
    my_generator = get_generator()
    print(my_generator)   # <generator object get_generator at 0x00000137DD091D80>
    # 3. 从生成器中获取每个元素.
    print(next(my_generator))   # 1
    print(next(my_generator))   # 2

    print('-' * 31)

    # 4. 遍历, 获取每个元素.
    for i in my_generator:
        print(i)