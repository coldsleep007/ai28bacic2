class Student():
    country = '中国'

    def __init__(self, name):
        self.name = name

    @classmethod
    def study(cls):

        cls.country = '华国'
        print('学习')

    @staticmethod  # 不能访问实例属性和实例方法
    def show():
        print(Student.country)
        Student.study()
        print('展示')


if __name__ == '__main__':
    s = Student('小明')
    print(s.name)
    # 建议使用类名调用类属性
    print(s.country)
    s.study()
    Student.show()



