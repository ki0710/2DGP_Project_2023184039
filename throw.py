from pico2d import *
import game_framework
import play_mode
import game_world

class Shuriken:
    def __init__(self, x, y, dir, owner):
        self.x = x
        self.y = y
        self.dir = dir
        self.owner = owner

        self.speed = 900
        self.damage = 5
        self.life_time = 1.3
        self.image = load_image('shuriken.png')

    def update(self):
        dt = game_framework.frame_time
        self.x += self.speed * self.dir * dt
        self.life_time -= dt

        # 충돌 판정
        if self.owner.index == 1:
            enemy = play_mode.common.player2
        else:
            enemy = play_mode.common.player1

        for hb in enemy.hurtboxes:
            l, b, r, t = enemy.get_world_box(hb, use_face_dir=False)
            if l < self.x < r and b < self.y < t:
                enemy.apply_hit(self.owner, self.damage, self.x, self.y)
                game_world.remove_object(self)
                return

        if self.life_time <= 0 or self.x < 0 or self.x > 1600:
            game_world.remove_object(self)

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale
        sx = int((self.x - cx) * s)
        sy = int((self.y - cy) * s)

        self.image.draw(sx, sy, 100*s, 100*s)
