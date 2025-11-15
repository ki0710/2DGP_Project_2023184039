from pico2d import load_image

W, H = 1400, 900

class Background_1:
    def __init__(self):
        self.image = load_image('background_colosseum.png')

    def draw(self):
        self.image.draw(W // 2, H // 2)

    def update(self):
        pass

class Background_2:
    def __init__(self):
        self.image = load_image('background_drum.png')

    def draw(self):
        self.image.draw(W // 2, H // 2)

    def update(self):
        pass

class Background_3:
    def __init__(self):
        self.image = load_image('background_marinpord.png')

    def draw(self):
        self.image.draw(W // 2, H // 2)

    def update(self):
        pass

class Background_4:
    def __init__(self):
        self.image = load_image('background_valley.png')

    def draw(self):
        self.image.draw(W // 2, H // 2)

    def update(self):
        pass

class Background_5:
    def __init__(self):
        self.image = load_image('background_village.png')

    def draw(self):
        self.image.draw(W // 2, H // 2)

    def update(self):
        pass