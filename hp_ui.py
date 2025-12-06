from pico2d import load_image

class HPBar1:
    def __init__(self, char, x, y):
        self.char = char
        self.x = x
        self.y = y
        self.bar  = load_image('hp_frame.png')   # 테두리
        self.fill = load_image('hp_fill.png')    # 채워지는 바
        self.max_hp = 100
        self.max_width = 900

    def update(self):
        pass

    def draw(self):
        # HP 비율
        ratio = self.char.hp / self.max_hp
        if ratio < 0:
            ratio = 0

        bar_width = int(self.max_width * ratio)
        w = int(self.max_width - bar_width)

        # 테두리
        self.bar.clip_composite_draw(0, 0, self.bar.w, self.bar.h, 0, 'h', self.x + 100, self.y)

        # fill
        self.fill.draw((self.x + 155) - (w//3.8), self.y+2, bar_width, 40)




class HPBar2:
    def __init__(self, char, x, y):
        self.char = char
        self.x = x
        self.y = y
        self.bar  = load_image('hp_frame.png')
        self.fill = load_image('hp_fill.png')
        self.max_hp = 100
        self.max_width = 900

    def update(self):
        pass

    def draw(self):
        # HP 비율
        ratio = self.char.hp / self.max_hp
        if ratio < 0:
            ratio = 0

        bar_width = int(self.max_width * ratio)
        w = int(self.max_width - bar_width)

        # 테두리
        self.bar.draw(self.x - 100, self.y, self.bar.w, self.bar.h)

        # fill은 좌우 반전해서 그림 (오른쪽에서 줄어드는 느낌)
        # self.fill.draw((self.x - 48) + (w // 4.5), self.y + 2, bar_width, 40)
        self.fill.composite_draw(0, 'h', (self.x - 155) + (w // 3.8), self.y + 2, bar_width, 40)
