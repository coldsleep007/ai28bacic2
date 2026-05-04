class Game():
    top_score = 0

    def __init__(self, name):
        self.name = name

    @classmethod
    def set_top_score(cls, score):
        if cls.top_score < score:
            cls.top_score = score
        return cls.top_score

    @staticmethod
    def show():
        print('历史最高分:')
        print(Game.top_score)

    def play(self, score):
        print(f'{self.name}开始游戏:')
        if score > Game.top_score:
            Game.set_top_score(score)


if __name__ == '__main__':
    g = Game('小明')
    g.play(25)
    g.show()







