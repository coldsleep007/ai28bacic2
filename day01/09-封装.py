class Students():
    def __init__(self, name='小敏', age=18, weight=50):
        self.__name = name
        self.__age = age
        self.__weight = weight

    def __get__name(self):
        return self.__name

    def set__name(self):
        self.__name = input('请输入姓名：')

    def set__age(self):
        # 对传进来的参数进行判断
        age = int(input('请输入年龄：'))
        if not str(age).isdigit():  # 这段代码的作用是判断变量 age 的值是否是一个“数字字符串”（比如 '123'），也就是说它是否可以被理解为一个整数。

            print('请输入数字！')

    def __get__age(self):
        return self.__age

    def __str__(self):
        return f'{self.__get__name(), self.__get__age()}'


if __name__ == '__main__':
    s = Students('小明', 25, 77)
    s.set__name()
    s.set__age()
    print(s)
