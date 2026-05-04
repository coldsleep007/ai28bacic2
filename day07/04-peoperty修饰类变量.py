class Student(object):
    def __init__(self):
        self.__name = ''

    def getname(self):
        return self.__name

    def setname(self,name):
        self.__name = name

    #property修饰类变量
    name = property(getname,setname)

if __name__ =='__main__':
    """
    s = Student()
    s.set_name('小敏')
    print(s.get_name())
    """
    s = Student()
    s.name = '小敏'
    print(s.name)