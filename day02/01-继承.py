class father(object):
    def __init__(self):
        self.sex = '男'

    def walk(self):
        print('走一走')


class son(father):
    pass



if __name__ =='__main__':
    s = son()
    print(s.sex)
    s.walk()