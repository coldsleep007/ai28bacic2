import copy

# 可变类型的浅拷贝 拷贝的是第1层内存地址
a = [1, 2, 3]
b = [4, 5, 6]
c = [a, b]
data_copy = copy.copy(c)
print(id(a))  # 1756228604224
print(id(b))  # 1756228606080
print(id(c))  # 1756230843008
print(id(data_copy))  # 1756228940544
print(id(c[0]), id(c[1]))  # 1756228604224 1756228606080
print(id(data_copy[0]), id(data_copy[1]))  # 1756228604224 1756228606080
print('*' * 25)

# 不可变类型的浅拷贝与不可变类型的深拷贝一样
a = (1, 2)
b = (3, 4)
data = (a, b)
data_copy = copy.copy(data)
print(id(a))  # 2110085279424
print(id(b))  # 2110085995904
print(id(data))  # 2110141464384
print(id(data_copy))  # 2110141464384
print('-' * 25)

# 可变类型的深拷贝 不管你嵌套多少层, 都会复制一份
d = [1, 2, 3]
e = [4, 5, 6]
f = [d, e]
data_copy1 = copy.deepcopy(f)
print(id(d))  # 2610994475776
print(id(e))  # 2610994306304
print(id(f))  # 2610997502656
print(id(data_copy1))  # 2610997503104
print(id(f[0]), id(f[1]))  # 2610994475776 2610994306304
print(id(data_copy1[0]), id(data_copy1[1]))  # 2611051269184 2611050944000
print('*' * 25)
