from pico2d import load_image
import play_mode
import common

W, H = 1400, 900

class Background_1:
    def __init__(self):
        self.image = load_image('background_colosseum.png')

    def draw(self):
        cx = int(play_mode.camera_x)
        cy = int(play_mode.camera_y)
        s = play_mode.scale
        visible_w = int(W / s)
        visible_h = int(H / s)


        self.image.clip_draw_to_origin( cx, cy, visible_w, visible_h, 0, 0 ,W, H)

    def update(self):
        pass



class Background_2:
    def __init__(self):
        self.image = load_image('background_drum.png')

    def draw(self):
        cx = int(play_mode.camera_x)
        cy = int(play_mode.camera_y)
        s = play_mode.scale
        visible_w = int(W / s)
        visible_h = int(H / s)

        self.image.clip_draw_to_origin(cx, cy, visible_w, visible_h, 0, 0, W, H)

    def update(self):
        pass



class Background_3:
    def __init__(self):
        self.image = load_image('background_marinpord.png')

    def draw(self):
        cx = int(play_mode.camera_x)
        cy = int(play_mode.camera_y)
        s = play_mode.scale
        visible_w = int(W / s)
        visible_h = int(H / s)

        self.image.clip_draw_to_origin(cx, cy, visible_w, visible_h, 0, 0, W, H)

    def update(self):
        pass



class Background_4:
    def __init__(self):
        self.image = load_image('background_valley.png')

    def draw(self):
        cx = int(play_mode.camera_x)
        cy = int(play_mode.camera_y)
        s = play_mode.scale
        visible_w = int(W / s)
        visible_h = int(H / s)

        self.image.clip_draw_to_origin(cx, cy, visible_w, visible_h, 0, 0, W, H)

    def update(self):
        pass



class Background_5:
    def __init__(self):
        self.image = load_image('background_village.png')

    def draw(self):
        cx = int(play_mode.camera_x)
        cy = int(play_mode.camera_y)
        s = play_mode.scale
        visible_w = int(W / s)
        visible_h = int(H / s)

        self.image.clip_draw_to_origin(cx, cy, visible_w, visible_h, 0, 0, W, H)

    def update(self):
        pass


# sky
class Sky_1:
    def __init__(self):
        self.image = load_image('sky_colosseum.png')

    def draw(self):
        self.image.draw(W // 2, H // 2)

    def update(self):
        pass

class Sky_2:
    def __init__(self):
        self.image = load_image('sky_drum.png')

    def draw(self):
        self.image.draw(W // 2, H // 2)

    def update(self):
        pass

class Sky_3:
    def __init__(self):
        self.image = load_image('sky_marinpord.png')

    def draw(self):
        self.image.draw(W // 2, H // 2)

    def update(self):
        pass

class Sky_4:
    def __init__(self):
        self.image = load_image('sky_valley.png')

    def draw(self):
        self.image.draw(W // 2, H // 2)

    def update(self):
        pass

class Sky_5:
    def __init__(self):
        self.image = load_image('sky_village.png')

    def draw(self):
        self.image.draw(W // 2, H // 2)

    def update(self):
        pass