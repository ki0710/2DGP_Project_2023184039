from pico2d import load_image

WIDTH, HEIGHT = 1400, 900

class Background:
    def __init__(self):
        self.image = load_image('background_marinpord.png')

    def draw(self):
        self.image.draw(WIDTH // 2, HEIGHT // 2)

    def update(self):
        pass