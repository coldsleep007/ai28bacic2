"""
生成器介绍:
    概述:
       生成器就是用来生成数据的,用一个,生成一个,可以节省大量的内存空间
       在 Python 中，生成器（Generator） 是一种特殊的迭代器，它通过一个普通的函数或表达式来按需产生值，
       而不是一次性将所有结果存储在内存中。生成器非常适合处理大量数据、无限序列或者延迟加载的场景。
    生成器写法:
       类似于列表,集合,字典推导式,换成小括号
    实现方式:
       1.推导式方式
       2.yeild关键字
    从生成器中获取数据
       1.next()函数,逐个获取
       2.遍历生成器即可
"""
list1 = [i for i in range(1, 6)]

print(list1)

set1 = {i for i in range(1, 6)}
print(set1)
print(type(set1))
# 生成器推导式写法
tuple1 = (i for i in range(1, 6))  # 生成器推导式

print(tuple1)  # <generator object <genexpr> at 0x0000021CD869DA50>
print(type(tuple1))   # <class 'generator'> 生成器类

my_generater = (i for i in range(1, 6))
print(next(my_generater)) # next()函数,逐个获取
print(next(my_generater))
print('-' * 26)
for i in my_generater:
    print(i)               
