"""
仿照链表，使用Python代码实现顺序表（一体式存储结构的形式）的如下功能：
1- 创建顺序表create
2- 往顺序表中头部添加元素add
3- 往顺序表中尾部添加元素append
4- 往顺序表的任意位置插入新元素insert
5- 从顺序表中删除元素delete
6- 更新顺序表中某个元素的值update
7- 查询顺序表的某个元素search
8- 对顺序表的所有元素遍历输出travel
9- 判断顺序表是否为空is_empty
10- 获取顺序表的元素个数get_size
"""


# class SeqList:
#     def __init__(self, cap=10):
#         """
#         初始化一个顺序表，默认容量为10
#         """
#         self._capacity = cap  # 容量
#         self._size = 0  # 当前元素个数
#         self._data = [None] * cap
#         # 存储空间初始化创建一个长度为 capacity 的列表，每个元素初始值都是
#         # None，表示这个位置还没有存储有效数据。
#
#     # 1. 创建顺序表（在__init__中完成）
#     @classmethod
#     def create(cls, elements=None):  # 传入的是一个列表
#         """
#         根据给定的列表创建顺序表
#         """
#         if elements is None:
#             elements = []
#         # 创建顺序表对象, 至少为 10或者是传入元素数量的两倍（保证有足够空间添加新元素）
#         seqlist = cls(capacity=max(10, len(elements) * 2))  # 初始容量至少为10或足够大
#         for elem in elements:
#             seqlist.append(elem)
#         return seqlist

class SeqList:
    def __init__(self, capacity=10):
        """
        初始化顺序表，默认容量为10
        """
        self._capacity = capacity  # 存储空间容量
        self._size = 0  # 当前元素个数
        self._data = [None] * capacity  # 存储数据的列表

    @classmethod
    def create(cls, elements=None):
        """
        根据传入的列表创建顺序表
        """
        if elements is None:
            elements = []
        # 确保初始容量至少为10 或者 足够大以容纳双倍元素
        init_capacity = max(10, len(elements) * 2)
        sl = cls(capacity=init_capacity)  # 这里调用的是带 capacity 的构造函数 ✅
        for elem in elements:
            sl.append(elem)  # 其中有self.size += 1
        return sl

    # 2. 头部添加元素
    def add(self, value):
        return self.insert(0, value)

    # 3. 尾部添加元素
    def append(self, value):
        if self._size >= self._capacity:
            self._resize(self._capacity * 2)  # 扩容
        self._data[self._size] = value
        self._size += 1
        return True

    # 4. 在任意位置插入新元素
    def insert(self, index, value):
        # if index >= self._capacity:
        #     raise IndentationError("插入索引超出范围")
        if index < 0 or index > self._size:
            raise IndexError("插入索引超出范围")
        if self._size >= self._capacity:
            self._resize(self._capacity * 2)
        # 后移元素666
        for i in range(self._size - 1, index - 1, -1):
            self._data[i + 1] = self._data[i]
        self._data[index] = value
        self._size += 1
        return True

        # 内部扩容/缩容函数
    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data
        self._capacity = new_capacity

    # 5. 删除某个元素（按值删除第一个匹配项）
    def delete(self, value):
        index = self.find_index(value)
        if index == -1:
            return False
        return self.delete_by_index(index)

    # 按索引删除666
    def delete_by_index(self, index):
        if index < 0 or index >= self._size:
            raise IndexError("删除索引超出范围")
        for i in range(index, self._size - 1):
            self._data[i] = self._data[i + 1]
        self._data[self._size - 1] = None
        self._size -= 1
        # 缩容升级功能
        if self._capacity > 10 and self._size <= self._capacity // 4:
            self._resize(max(10, self._capacity // 2))
        return True

    # 6. 更新某个位置的值
    def update(self, index, new_value):
        if index < 0 or index >= self._size:
            raise IndexError("更新索引超出范围")
        self._data[index] = new_value
        return True

    # 7. 查询某个元素是否存在 / 获取某个位置的元素666
    def search(self, index=None, value=None):
        if index is not None:
            if index < 0 or index >= self._size:
                raise IndexError("查询索引超出范围")
            return self._data[index]
        elif value is not None:
            return self.find_index(value) != -1
        else:
            raise ValueError("必须提供index或value参数")

    # 查找某个值的索引（只返回第一个匹配）
    def find_index(self, value):
        for i in range(self._size):
            if self._data[i] == value:
                return i
        return -1

    # 8. 遍历输出所有元素
    def travel(self):
        result = []
        for i in range(self._size):
            result.append(self._data[i])
        print(result)

    # 9. 判断是否为空
    def is_empty(self):
        return self._size == 0

    # 10. 获取当前元素个数
    def get_size(self):
        return self._size


if __name__ == '__main__':
    # 创建顺序表
    # 创建顺序表
    sl = SeqList.create([10, 20, 30])

    # 添加元素
    sl.add(5)  # 头部添加
    sl.append(40)  # 尾部添加
    sl.insert(2, 25)  # 在索引2处插入25
    sl.insert(1, 9)

    # 输出顺序表
    print("遍历顺序表：")
    sl.travel()  # [5, 10, 25, 20, 30, 40]

    # 删除元素
    sl.delete(20)  # 删除值为20的元素

    # 修改元素
    sl.update(3, 35)  # 修改索引3的值为35

    # 查询元素
    print("查找索引2的值:", sl.search(index=2))  # 输出25
    print("是否包含35:", sl.search(value=35))  # True

    # 获取大小和判空
    print("当前元素个数:", sl.get_size())
    print("是否为空:", sl.is_empty())

    # 再次遍历
    print("最终顺序表：")
    sl.travel()

