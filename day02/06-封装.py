# 1.定义师傅类
class Master(object):
    # 1.1 属性
    def __init__(self):
        self.kofu = '[传统方法]'

    # 1.2 方法
    def make_cake(self):
        print(f'使用{self.kofu}摊煎饼')


# 2.定义黑马类
class Heima(object):
    # 1.1 属性
    def __init__(self):
        self.kofu = '[AI方法]'

    # 1.2 方法
    def make_cake(self):
        print(f'使用{self.kofu}摊煎饼')


# 3.定义徒弟类
class Tudi(Master,Heima):
    # 1.1 属性
    def __init__(self):
        self.kofu = '[独创技术]'
        self.__money = 100  #私有化

    def set__money(self,money):
        self.__money = money

    def get__money(self):
        return self.__money
    # 1.2 方法
    def __make_cake(self):
        print(f'使用{self.kofu}摊煎饼')

    # 1.3 使用老师傅的技术
    def master_make_cake(self):
        Master.__init__(self)
        Master.make_cake(self)

    # 1.4 使用黑马技术
    def heima_make_cake(self):
        Heima.__init__(self)
        Heima.make_cake(self)

    def make(self):     #定义共有方法访问私有方法
        self.__make_cake()

class Tusun(Tudi):
    pass

if __name__ =='__main__':
    ts = Tusun()
    ts.set__money(6000)
    print(ts.get__money())
    ts.make()

