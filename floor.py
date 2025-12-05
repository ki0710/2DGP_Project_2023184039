from pico2d import *
import play_mode

class Floor_1:
    def __init__(self):
        self.image = load_image('floor_colosseum.png')
        self.TOP_Y = 50

    def draw(self):
        cx = int(play_mode.camera_x)
        cy = int(play_mode.camera_y)
        s = play_mode.scale

        self.image.draw((750 - cx) * s, (40 - cy) * s, 1500 * s, 80 * s)
        # draw_rectangle(*self.get_bb())

    def update(self):
        pass

    def get_bb(self):
        return 0, 0, 1600, self.TOP_Y

    @property
    def top(self):
        return self.TOP_Y

    def handle_collision(self, group, other):
        pass



class Floor_2:
    def __init__(self):
        self.image = load_image('floor_drum.png')
        self.TOP_Y = 50

    def draw(self):
        cx = int(play_mode.camera_x)
        cy = int(play_mode.camera_y)
        s = play_mode.scale

        self.image.draw((750 - cx) * s, (40 - cy) * s, 1500 * s, 80 * s)
        # draw_rectangle(*self.get_bb())

    def update(self):
        pass

    def get_bb(self):
        return 0, 0, 1600, self.TOP_Y

    @property
    def top(self):
        return self.TOP_Y

    def handle_collision(self, group, other):
        pass



class Floor_3:
    def __init__(self):
        self.image = load_image('floor_marinpord.png')
        self.TOP_Y = 50

    def draw(self):
        cx = int(play_mode.camera_x)
        cy = int(play_mode.camera_y)
        s = play_mode.scale

        self.image.draw((750 - cx) * s, (30 - cy) * s, 1500 * s, 50 * s)
        # draw_rectangle(*self.get_bb())

    def update(self):
        pass

    def get_bb(self):
        return 0, 0, 1600, self.TOP_Y

    @property
    def top(self):
        return self.TOP_Y

    def handle_collision(self, group, other):
        pass



class Floor_4:
    def __init__(self):
        self.image = load_image('floor_valley.png')
        self.TOP_Y = 50

    def draw(self):
        cx = int(play_mode.camera_x)
        cy = int(play_mode.camera_y)
        s = play_mode.scale

        self.image.draw((750 - cx) * s, (40 - cy) * s, 1500 * s, 80 * s)
        # draw_rectangle(*self.get_bb())

    def update(self):
        pass

    def get_bb(self):
        return 0, 0, 1600, self.TOP_Y

    @property
    def top(self):
        return self.TOP_Y

    def handle_collision(self, group, other):
        pass



class Floor_5:
    def __init__(self):
        self.image = load_image('floor_village.jpg')
        self.TOP_Y = 50

    def draw(self):
        cx = int(play_mode.camera_x)
        cy = int(play_mode.camera_y)
        s = play_mode.scale

        self.image.draw((750 - cx) * s, (30 - cy) * s, 1500 * s, 60 * s)
        # draw_rectangle(*self.get_bb())

    def update(self):
        pass

    def get_bb(self):
        return 0, 0, 1600, self.TOP_Y

    @property
    def top(self):
        return self.TOP_Y

    def handle_collision(self, group, other):
        pass
