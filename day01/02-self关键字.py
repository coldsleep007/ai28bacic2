class car:
    def run(self):
        print('汽车会跑!')
        print(f'self:{self}')


if __name__ == '__main__':
    d = car()
    c.run()
    print(c)  # <__main__.car object at 0x000002260E8518B0>
    print(d)  # <__main__.car object at 0x000002260EA1D7F0>
