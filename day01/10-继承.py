class A():
    def __init__(self):
        print("初始化")

    def eat(self):
        print("吃东西")

    pass


class B(A):
    def __init__(self):
        super().__init__()
        print("初始化B")

    def drink(self):
        print('喝水')

    def eat(self):
        super().eat()
        print("吃苹果")

class D():
    pass


class C(A, D):
    pass


if __name__ == '__main__':
    # a = A()
    # b = B()
    # b.eat()
    # c = C()
    # # c.eat()
    # c.eat()
    print(C.mro())  # 查继承关系[<class '__main__.C'>, <class '__main__.A'>, <class '__main__.D'>, <class 'object'>]
    print(B.mro())  # 查继承关系[<class '__main__.B'>, <class '__main__.A'>, <class 'object'>]
