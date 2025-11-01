from pico2d import load_image

W, H = 1400, 900

class Background:
    def __init__(self):
        self.image = load_image('background_marinpord.png')

    def draw(self):
        self.image.draw(W // 2, H // 2)

    def update(self):
        pass