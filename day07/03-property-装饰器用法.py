"""
概述:
用来修饰函数,目的简化代码开发
格式:
1.@property  修饰的是获取值的方法,即get_xxx方法
  @方法名.setter 修饰的是设置值的方法,即set_xxx方法,方法名为@property修饰的方法名
2.property充当类变量
  类变量名 = property(获取值的方法,设置值的方法)
"""


class Student(object):
    def __init__(self):
        self.__name = ''

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, name):
        self.__name = name


if __name__ == '__main__':
    """
    s = Student()
    s.set_name('小敏')
    print(s.get_name())
    """
    s = Student()
    s.name = '小敏'
    print(s.name)
