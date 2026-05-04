class student(object):
    teacher_name = '小美'

    def __init__(self):
        self.name = '张三'

    def method01(self):        #普通方法
        print(student.teacher_name) #类名.方式访问类变量

    @staticmethod
    def method02():  # 静态方法可以不用加self
        print(student.teacher_name)  # 类名.方式访问类变量

    @classmethod
    def method03(cls):  # 类方法 第一个参数是cls
        print(cls.teacher_name)  # 类名.方式访问类变量


if __name__ =='__main__':
    s = student()
    s.method01()
    s.method02()
    s.method03()