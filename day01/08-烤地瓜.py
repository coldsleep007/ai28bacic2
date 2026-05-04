class Sweetpotato():
    def __init__(self, time):
        self.time = time

        if self.time >= 0 and self.time < 3:
            self.status = "生的"
        elif self.time >= 3 and self.time < 7:
            self.status = "半生不熟"
        elif self.time >= 7 and self.time < 12:
            self.status = "熟了"
        elif self.time >= 12:
            self.status = "糊了"

        self.flavour = []


    def bbq(self, time):
        self.time += time
        if self.time >= 0 and self.time < 3:
            self.status = "生的"
        elif self.time >= 3 and self.time < 7:
            self.status = "半生不熟"
        elif self.time >= 7 and self.time < 12:
            self.status = "熟了"
        elif self.time >= 12:
            self.status = "糊了"
        else:
            print("输入的参数值有误")

    def __str__(self):
        return f"地瓜被烤的时间{self.time}分钟，状态{self.status}，添加的调料有{self.flavour}"


