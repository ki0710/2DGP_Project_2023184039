from pico2d import load_image
import play_mode
import common

W, H = 1400, 900

class Background_1:
    def __init__(self):
        self.image = load_image('background_colosseum.png')

    def draw(self):
        cx = int(play_mode.camera_x)
        s = play_mode.scale

        # 카메라가 배경에서 보는 실제 폭 = W / scale
        visible_w = int(W / s)
        visible_h = int(H / s)

        # 배경 높이는 Zoom하지 않는다고 했으므로,
        # y 방향은 고정
        cy = 0

        # 배경에서 (cx, cy)~(cx + visible_w, visible_h)을 잘라 화면 전체에 확대해서 붙임.
        self.image.clip_draw_to_origin(
            cx, cy,  # 잘라올 위치 (카메라 기준)
            visible_w, visible_h,  # 잘라올 크기
            0, 0,  # 화면 좌측 아래에 붙임
            W, H  # 화면 전체에 확대해서 그림
        )

    def update(self):
        pass



class Background_2:
    def __init__(self):
        self.image = load_image('background_drum.png')

    def draw(self):
        cx = int(play_mode.camera_x)
        cy = int(play_mode.camera_y)
        s = play_mode.scale

        self.image.draw((W // 2 - cx) * s, (H // 2) * s - cy, W * s, H * s)

    def update(self):
        pass



class Background_3:
    def __init__(self):
        self.image = load_image('background_marinpord.png')

    def draw(self):
        cx = int(play_mode.camera_x)
        cy = int(play_mode.camera_y)
        s = play_mode.scale

        self.image.draw((W // 2 - cx) * s, (H // 2) * s - cy, W * s, H * s)

    def update(self):
        pass



class Background_4:
    def __init__(self):
        self.image = load_image('background_valley.png')

    def draw(self):
        cx = int(play_mode.camera_x)
        cy = int(play_mode.camera_y)
        s = play_mode.scale

        self.image.draw((W // 2 - cx) * s, (H // 2) * s - cy, W * s, H * s)

    def update(self):
        pass



class Background_5:
    def __init__(self):
        self.image = load_image('background_village.png')

    def draw(self):
        cx = int(play_mode.camera_x)
        cy = int(play_mode.camera_y)
        s = play_mode.scale

        self.image.draw((W // 2 - cx) * s, (H // 2) * s - cy, W * s, H * s)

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