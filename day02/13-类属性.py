# class Person():
#     count = 0
#
#     def __init__(self,name):
#         self.name = name
#
#         # 只能通过雷属性定义 每个对象公有的属性
#         Person.count += 1
#
#     def eat(self):
#         print('吃饭')
#
#
# if __name__ == '__main__':
#     p1 = Person("a")
#     p2 = Person("a")
#     p3 = Person("a")
#     print(f'创建了{Person.count}个对象')

class Student:
    country = '中国'
    language = '中文'

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Student.province = '北京'

    def __str__(self):
        return f'{self.name} {self.age} {self.country} {self.language} {Student.province}'


if __name__ == '__main__':
    s = Student('张三', 18)
    print(Student.country)
    print(Student.language)
    print(Student.province)
