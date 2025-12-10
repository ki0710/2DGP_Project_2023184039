from pico2d import *
import game_framework
import play_mode
import game_world

class Shuriken:
    def __init__(self, x, y, dir, owner):
        self.x = x
        self.y = y
        self.dir = dir          # 기존 유지 (좌우만 판단)
        self.owner = owner

        self.speed = 900
        self.damage = 8
        self.life_time = 1.3
        self.image = load_image('shuriken.png')

        #
        self.vertical_dir = -1  # ↘/↙ 로 보내려면 -1 (아래)
        self.vertical_speed_ratio = 0.7  # 대각선 각도 조절 (0~1)

    def update(self):
        dt = game_framework.frame_time

        # 기존 좌우 이동
        self.x += self.speed * self.dir * dt

        self.y += self.speed * self.vertical_dir * self.vertical_speed_ratio * dt

        self.life_time -= dt

        # 충돌 대상
        if self.owner.index == 1:
            enemy = play_mode.common.player2
        else:
            enemy = play_mode.common.player1

        # 충돌 체크
        for hb in enemy.hurtboxes:
            l, b, r, t = enemy.get_world_box(hb, use_face_dir=False)
            if l < self.x < r and b < self.y < t:
                enemy.apply_hit(self.owner, self.damage, self.x, self.y)
                game_world.remove_object(self)
                return

        # 화면 밖 or lifetime 종료
        if self.life_time <= 0 or self.x < 0 or self.x > 1600 or self.y < 0 or self.y > 900:
            game_world.remove_object(self)

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.x - cx) * s)
        sy = int((self.y - cy) * s)

        if self.dir == 1:
            self.image.draw(sx, sy-30, 70 * s, 70 * s)
        else:
            self.image.composite_draw(0, 'h', sx, sy-30, 70 * s, 70 * s)



class Zorothrow:
    def __init__(self, x, y, dir, owner):
        self.x = x
        self.y = y
        self.dir = dir
        self.owner = owner

        self.speed = 600
        self.damage = 8
        self.life_time = 0.7
        self.image = load_image('zoro_throw.png')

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

        # dir == 1 → 오른쪽, dir == -1 → 왼쪽
        if self.dir == 1:
            # 반전 없이 그리기
            self.image.draw(sx, sy, 200* s, 250 * s)

        else:
            # 좌우 반전해서 그리기
            self.image.composite_draw(0, 'h', sx, sy, 200 * s, 250 * s)


class Usopp1:
    def __init__(self, x, y, dir, owner):
        self.x = x
        self.y = y
        self.dir = dir
        self.owner = owner

        self.speed = 900
        self.damage = 4
        self.life_time = 1.3
        self.image = load_image('usopp1.png')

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

        # dir == 1 → 오른쪽, dir == -1 → 왼쪽
        if self.dir == 1:
            # 반전 없이 그리기
            self.image.draw(sx, sy-20, 45 * s, 45 * s)

        else:
            # 좌우 반전해서 그리기
            self.image.composite_draw(0, 'h', sx, sy-20, 45 * s, 45 * s)


class Usopp2:
    def __init__(self, x, y, dir, owner):
        self.x = x
        self.y = y
        self.dir = dir
        self.owner = owner

        self.speed = 900
        self.damage = 8
        self.life_time = 1.3
        self.image = load_image('usopp2.png')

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

        # dir == 1 → 오른쪽, dir == -1 → 왼쪽
        if self.dir == 1:
            # 반전 없이 그리기
            self.image.draw(sx, sy, 60 * s, 60 * s)

        else:
            # 좌우 반전해서 그리기
            self.image.composite_draw(0, 'h', sx, sy, 60 * s, 60 * s)


class Usopp3:
    def __init__(self, x, y, dir, owner):
        self.x = x
        self.y = y
        self.dir = dir
        self.owner = owner

        self.speed = 900
        self.damage = 10
        self.life_time = 1.3
        self.image = load_image('usopp3.png')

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

        # dir == 1 → 오른쪽, dir == -1 → 왼쪽
        if self.dir == 1:
            # 반전 없이 그리기
            self.image.draw(sx, sy+50, 200 * s, 200 * s)

        else:
            # 좌우 반전해서 그리기
            self.image.composite_draw(0, 'h', sx, sy+50, 200 * s, 200 * s)


class Usopp4:
        def __init__(self, x, y, dir, owner):
            self.x = x
            self.y = y
            self.dir = dir
            self.owner = owner

            self.speed = 900
            self.damage = 20
            self.life_time = 1.3
            self.image = load_image('usopp4.png')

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

            # dir == 1 → 오른쪽, dir == -1 → 왼쪽
            if self.dir == 1:
                # 반전 없이 그리기
                self.image.draw(sx, sy+50, 200 * s, 400 * s)

            else:
                # 좌우 반전해서 그리기
                self.image.composite_draw(0, 'h', sx, sy+50, 200 * s, 400 * s)
