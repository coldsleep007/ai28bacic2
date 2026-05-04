# init()之无参数情况 在Python中，有一些可以给Python类增加魔力的特殊方法，我们称之为魔法方法。
# 在特殊情况下会被自动调用，不需要开发者手动去调用。

class car():
    def __init__(self, color, num):
        self.color = color
        self.num = num

    def __str__(self):
        pass
        # return f'颜色:{c1.color},数量:{c1.num}'

    def __del__(self):
        print(f'删除了')


if __name__ == '__main__':
    c1 = car('红色', 3)
    print(c1)
    del c1
