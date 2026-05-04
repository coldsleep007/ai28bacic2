class car():
    def run(self):
        print('汽车会跑!')





if __name__ =='__main__':
    c1 = car()
    c1.color = 'red'
    c1.num = 4
    print(f'汽车颜色:{c1.color},轮胎数:{c1.num}')

    c2 = car()
    c2.run()

    print(f'汽车颜色:{c2.color},轮胎数:{c2.num}')

