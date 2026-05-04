#  定义一个star类(明星类)， 通过明星类创建一个zhou_xing_chi对象
# class star():
#     def __init__(self):
#         self.name = '周星驰'
#         self.movie = '功夫'
#
#     def playing(self):
#         print(f'{self.name}演出了{self.movie},非常好看')
#
#     def print(self):
#         print(f'{self.name}是我的偶像,我非常喜欢看他的电影{self.movie}')
#
#     def __del__(self):
#         print(f'我不喜欢{self.name}了')
#
#     def __str__(self):
#         return f'{self.name}是明星，电影是{self.movie}'
#
#
# if __name__ == '__main__':
#     # d = []
#     #
#     # for i in range(5):
#     #     a = star()
#     #     a.name = input('亲输入你喜欢的明星:')
#     #     a.movie = input('请输入电影名:')
#     #     d.append(a)
#     #
#     # for i in range(5):
#     #     d[i].playing()
#     #     d[i].print()
#     #
#     # for i in range(5):
#     #     del d[0]
#     d = star()
#     print(d)


"""
1. 家具分不同的类型，并占用不同的面积
2. 输出家具信息时，显示家具的类型和家具占用的面积
3. 房子有自己的地址和占用的面积
4. 房子可以添加家具，如果房子的剩余面积可以容纳家具，则提示家具添加成功；否则提示添加失败
5. 输出房子信息时，可以显示房子的地址、占地面积、剩余面积
"""


# 家具
class Furniture():
    def __init__(self, name, area):
        self.name = name
        self.area = area

    def __str__(self):
        return f'家具是{self.name}，占用面积是{self.area}'

    def __del__(self):
        print(f'{self.name}被删除了')


class House():
    def __init__(self, address, area):
        self.address = address
        self.area = area
        self.free_area = area
        self.furniture = list()

    def __str__(self):

        return f'地址是{self.address}，剩余面积是{self.free_area}'

    def add_Furniture(self, f):
        if self.free_area > f.area:
            self.furniture.append(f)
            self.free_area -= f.area
            print('ok:已经存放到房间中🥰')
            F = []
            for i in self.furniture:
                F.append(i.name)
            print(f'当前房间的家具有:{F}')
        else:
            print('家具太大了, 添加失败😭')


if __name__ == '__main__':
    
    f = Furniture('bed', 4)
    h = House('翻斗花园408', 150)
    h.add_Furniture(f)
    print(h)
