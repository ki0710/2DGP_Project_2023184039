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
        ratio = max(0.0, min(1.0, self.char.hp / self.max_hp))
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
        ratio = max(0.0, min(1.0, self.char.hp / self.max_hp))
        if ratio < 0:
            ratio = 0

        bar_width = int(self.max_width * ratio)
        w = int(self.max_width - bar_width)

        # 테두리
        self.bar.draw(self.x - 100, self.y, self.bar.w, self.bar.h)

        # fill
        self.fill.composite_draw(0, 'h', (self.x - 155) + (w // 3.8), self.y + 2, bar_width, 40)



class Supergauge1:
    def __init__(self, char, x, y):
        self.char = char
        self.x = x
        self.y = y
        self.bar = load_image('hp_frame.png')
        self.fill = load_image('super_fill.png')
        self.icon = load_image(f'{char.name}_icon.png')
        self.max_super = 100
        self.max_width = 520

    def update(self):
        pass

    def draw(self):
        # HP 비율
        ratio = max(0.0, min(1.0, self.char.super_gauge / self.max_super))
        if ratio < 0:
            ratio = 0

        bar_width = int(self.max_width * ratio)
        w = int(self.max_width - bar_width)

        # 테두리
        self.bar.clip_composite_draw(0, 0, self.bar.w, self.bar.h, 0, 'h', self.x+9, self.y, self.bar.w//2, self.bar.h//2)

        # fill
        self.fill.draw((self.x+20) - (w // 5), self.y + 2, bar_width, 20)

        self.icon.draw(142, 770, 150, 180)

class Supergauge2:
    def __init__(self, char, x, y):
        self.char = char
        self.x = x
        self.y = y
        self.bar = load_image('hp_frame.png')
        self.fill = load_image('super_fill.png')
        self.icon = load_image(f'{char.name}_icon.png')
        self.max_super = 100
        self.max_width = 520

    def update(self):
        pass

    def draw(self):
        # HP 비율
        ratio = max(0.0, min(1.0, self.char.super_gauge / self.max_super))
        if ratio < 0:
            ratio = 0

        bar_width = int(self.max_width * ratio)
        w = int(self.max_width - bar_width)

        # 테두리
        self.bar.draw(self.x - 9, self.y, self.bar.w//2, self.bar.h//2)

        # fill
        self.fill.composite_draw(0, 'h', (self.x-20) + (w // 5), self.y + 2, bar_width, 20)

        self.icon.draw(1257, 770, 150, 180)