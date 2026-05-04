class fruit():
    def juice(self):
        print('榨出果汁')


class apple(fruit):
    def juice(self):
        print('苹果榨汁')


class orange(fruit):
    def juice(self):
        print('橘子榨汁')


def tea_shop(fruit_obj):
    fruit_obj.juice()


def my_add(arg1,arg2):
    print(arg1+arg2)


if __name__ == '__main__':
    ob1 = apple()
    tea_shop(ob1)
    ob2 = orange()
    tea_shop(ob2)
    my_add(1,2)
    my_add([1,2],[3,4])
    my_add('gfnd','sngn')







