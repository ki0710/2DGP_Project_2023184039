from pico2d import *


class Floor_1:
    def __init__(self):
        self.image = load_image('floor_colosseum.png')

    def draw(self):
        self.image.draw(700, 30)
        draw_rectangle(*self.get_bb())

    def update(self):
        pass

    def get_bb(self):
        return 0, 0, 1600, 50

    def handle_collision(self, group, other):
        if group == 'player1:floor' or group == 'player2:floor':
            pass

class Floor_2:
    def __init__(self):
        self.image = load_image('floor_drum.png')

    def draw(self):
        self.image.draw(700, 30)
        draw_rectangle(*self.get_bb())

    def update(self):
        pass

    def get_bb(self):
        return 0, 0, 1600, 50

    def handle_collision(self, group, other):
        if group == 'player1:floor' or group == 'player2:floor':
            pass

class Floor_3:
    def __init__(self):
        self.image = load_image('floor_marinpord.png')

    def draw(self):
        self.image.draw(700, 30)
        draw_rectangle(*self.get_bb())

    def update(self):
        pass

    def get_bb(self):
        return 0, 0, 1600, 50

    def handle_collision(self, group, other):
        if group == 'player1:floor' or group == 'player2:floor':
            pass

class Floor_4:
    def __init__(self):
        self.image = load_image('floor_valley.png')

    def draw(self):
        self.image.draw(700, 30)
        draw_rectangle(*self.get_bb())

    def update(self):
        pass

    def get_bb(self):
        return 0, 0, 1600, 50

    def handle_collision(self, group, other):
        if group == 'player1:floor' or group == 'player2:floor':
            pass

class Floor_5:
    def __init__(self):
        self.image = load_image('floor_village.jpg')

    def draw(self):
        self.image.draw(700, 30)
        draw_rectangle(*self.get_bb())

    def update(self):
        pass

    def get_bb(self):
        return 0, 0, 1600, 50

    def handle_collision(self, group, other):
        if group == 'player1:floor' or group == 'player2:floor':
            pass
