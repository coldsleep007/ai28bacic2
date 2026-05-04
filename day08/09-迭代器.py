my_list = [1, 2, 3]
my_iterator = iter(my_list)

print(next(my_iterator))  # 输出: 1
print(next(my_iterator))  # 输出: 2
print(next(my_iterator))  # 输出: 3
# print(next(my_iterator))  # 抛出 StopIteration 异常

listNode = [1,2,3,4,5]
newList = list(reversed(listNode))
print(newList)

from multiprocessing import Process, Value, Array

# 共享一个整数（初始化为 0）
shared_num = Value('i', 0)

# 共享一个字符数组（长度为 5，初始化为 'hello'）
shared_arr = Array('c', b'hello')