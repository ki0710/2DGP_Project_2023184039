from pico2d import load_image


class Floor:
    def __init__(self):
        self.image = load_image('floor_marinpord.png')

    def draw(self):
        self.image.draw(700, 30)

    def update(self):
        pass
