from pico2d import load_image


class Floor_1:
    def __init__(self):
        self.image = load_image('floor_colosseum.png')

    def draw(self):
        self.image.draw(700, 30)

    def update(self):
        pass

class Floor_2:
    def __init__(self):
        self.image = load_image('floor_drum.png')

    def draw(self):
        self.image.draw(700, 30)

    def update(self):
        pass

class Floor_3:
    def __init__(self):
        self.image = load_image('floor_marinpord.png')

    def draw(self):
        self.image.draw(700, 30)

    def update(self):
        pass

class Floor_4:
    def __init__(self):
        self.image = load_image('floor_valley.png')

    def draw(self):
        self.image.draw(700, 30)

    def update(self):
        pass

class Floor_5:
    def __init__(self):
        self.image = load_image('floor_village.jpg')

    def draw(self):
        self.image.draw(700, 30)

    def update(self):
        pass
