class Car:
    def __init__(self):
        self.color = 'black'

    def run(self):
        print(self)
        print('汽车会跑!')

    def print(self):
        print(self.color)


if __name__ == '__main__':
    c = Car()
    c.run()    # <__main__.Car object at 0x000001E887F77EF0>
    c.print()
    b = c
    print(b.color)
    b.run()
    print(c)        # <__main__.Car object at 0x0000022673C57B90>
    print(b)        # <__main__.Car object at 0x0000022673C57B90>
    print(id(c))
    print(id(b))
    print(hex(id(b)))   # 0x1ec32047fe0




