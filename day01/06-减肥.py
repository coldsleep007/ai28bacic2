class student():
    def __init__(self):
        self.weight = 100

    def run(self):
        self.weight -= 0.5
        print(f'当前体重:{self.weight}')

    def eat(self):
        self.weight += 2
        print(f'当前体重:{self.weight}')


if __name__ == '__main__':
    xm = student()
    xm.run()
    xm.run()
    xm.run()
    xm.run()
    xm.run()
    xm.run()
