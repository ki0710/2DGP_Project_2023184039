from pico2d import load_image
import game_framework
import play_mode

class Effectguard:
    def __init__(self, x, y):
        # 월드 좌표 (플레이어/바닥과 같은 기준)
        self.x = x
        self.y = y
        self.image = load_image('effect_guard.png')

        self.timer = 0.0
        self.duration = 0.15  # 0.15초 후에 자동 삭제

    def update(self):
        self.timer += game_framework.frame_time
        if self.timer >= self.duration:
            import game_world
            game_world.remove_object(self)  # 이펙트 삭제

    def draw(self):
        s = play_mode.scale
        # 카메라 + 줌 적용
        sx = (self.x - play_mode.camera_x) * s
        sy = (self.y - play_mode.camera_y) * s

        # 이펙트 크기
        size = 120 * s
        self.image.draw(sx+20, sy, size, size)


class Effectluffy:
    def __init__(self, x, y):
        # 월드 좌표 (플레이어/바닥과 같은 기준)
        self.x = x
        self.y = y
        self.image = load_image('effectluffy.png')

        self.timer = 0.0
        self.duration = 0.15  # 0.15초 후에 자동 삭제

    def update(self):
        self.timer += game_framework.frame_time
        if self.timer >= self.duration:
            import game_world
            game_world.remove_object(self)  # 이펙트 삭제

    def draw(self):
        s = play_mode.scale
        # 카메라 + 줌 적용
        sx = (self.x - play_mode.camera_x) * s
        sy = (self.y - play_mode.camera_y) * s

        # 이펙트 크기
        size = 70 * s
        self.image.draw(sx, sy, size, size)



class Effectluffy_special:
    def __init__(self, x, y):
        # 월드 좌표 (플레이어/바닥과 같은 기준)
        self.x = x
        self.y = y
        self.image = load_image('effectluffy_special.png')

        self.timer = 0.0
        self.duration = 0.15  # 0.15초 후에 자동 삭제

    def update(self):
        self.timer += game_framework.frame_time
        if self.timer >= self.duration:
            import game_world
            game_world.remove_object(self)  # 이펙트 삭제

    def draw(self):
        s = play_mode.scale
        # 카메라 + 줌 적용
        sx = (self.x - play_mode.camera_x) * s
        sy = (self.y - play_mode.camera_y) * s

        # 이펙트 크기
        size = 120 * s
        self.image.draw(sx, sy, size, size)
