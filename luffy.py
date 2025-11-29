from pico2d import *
from sdl2 import *
import game_framework
from state_machine import StateMachine


# =========================================================
# LUFFY 클래스
# =========================================================
class Luffy:
    def __init__(self, index):
        self.x, self.y = 400, 90
        self.frame = 0
        self.face_dir = 1
        self.dir = 0
        self.index = index
        self.is_grounded = True
        self.image = load_image('luffy_sprite.png')

        # 충돌 처리
        self.pushbox = (-20, -40, 40, 80)

        # 눌린 키 상태
        self.pressed_keys = set()

        # 점프 관련 변수
        self.jump_velocity = 0.0
        self.jump_speed = 700
        self.gravity = 2000
        self.jump_count = 2
        self.is_jumping = False
        self.base_y = 90
        self.jump_attack_used = False  # 점프중 공격 한번

        # 대시 관련 변수
        self.dash_start_time = 0
        self.dash_duration = 0.20  # 대시 유지
        self.dash_speed = 1000  # 대시 속도
        self.last_dash_time = -999  # 마지막 대시 사용 시각
        self.dash_cooldown = 0.6  # 쿨타임

        # 상태 객체 생성
        self.IDLE = Idle(self)
        self.Run = Run(self)
        self.Guard = Guard(self)
        self.Jump = Jump(self)
        self.Dash = Dash(self)
        self.Attack = Attack(self)
        self.Attack2 = Attack2(self)
        self.Attack3 = Attack3(self)
        self.SpecialAttack = SpecialAttack(self)
        self.JumpAttack = JumpAttack(self)
        self.JumpDownAttack = JumpDownAttack(self)

        # 상태 머신 초기화
        self.state_machine = StateMachine(self.IDLE, {
            self.IDLE: {},
            self.Run: {},
            self.Guard: {},
            self.Jump: {},
            self.Dash: {},
            self.Attack: {},
            self.Attack2: {},
            self.Attack3: {},
            self.SpecialAttack: {},
            self.JumpAttack: {},
            self.JumpDownAttack: {},
        })

    def _update_state(self):
        # 입력 감지
        if self.index == 1:
            left = SDLK_a in self.pressed_keys
            right = SDLK_d in self.pressed_keys
            guard = SDLK_s in self.pressed_keys
            jump = SDLK_k in self.pressed_keys
            dash = SDLK_l in self.pressed_keys
            attack = SDLK_j in self.pressed_keys
            attack2 = SDLK_u in self.pressed_keys
            attack3 = SDLK_i in self.pressed_keys
            special_attack = SDLK_o in self.pressed_keys
        else:
            left = SDLK_LEFT in self.pressed_keys
            right = SDLK_RIGHT in self.pressed_keys
            guard = SDLK_DOWN in self.pressed_keys
            jump = SDLK_KP_2 in self.pressed_keys
            dash = SDLK_KP_3 in self.pressed_keys
            attack = SDLK_KP_1 in self.pressed_keys
            attack2 = SDLK_KP_4 in self.pressed_keys
            attack3 = SDLK_KP_5 in self.pressed_keys
            special_attack = SDLK_KP_6 in self.pressed_keys

        # 공격 중에는 상태 변경 금지
        if isinstance(self.state_machine.cur_state, Attack) or \
                isinstance(self.state_machine.cur_state, Attack2) or \
                isinstance(self.state_machine.cur_state, Attack3) or \
                isinstance(self.state_machine.cur_state, SpecialAttack) or \
                isinstance(self.state_machine.cur_state, JumpAttack) or \
                isinstance(self.state_machine.cur_state, JumpDownAttack):
            return
        # Dash 중이면 다른 입력 무시
        if isinstance(self.state_machine.cur_state, Dash):
            return

        # 점프 중일 때 상태 전이 (점프 공격 우선 처리)
        if self.is_jumping:
            # --- [더블 점프 로직 추가] ---
            # 이미 공중에 있고, 점프 키가 눌려 있으며, 남은 점프 횟수가 0보다 클 때
            if jump and self.jump_count > 0:
                # 상태 전환이 아니라 직접 더블 점프 물리 적용
                if self.do_double_jump():
                    # 성공적으로 더블점프 처리됨 -> 바로 리턴 (더 이상 상태 전환 안 함)
                    return

            # 점프 중 아래 + 공격 (JumpDownAttack)
            if guard and attack:
                self.state_machine.change_state(self.JumpDownAttack)
                return

            # 점프 중 기본 공격 (JumpAttack)
            if attack:
                # 이미 한 번 사용했으면 무시
                if self.jump_attack_used:
                    return

                # 첫 공중 공격이면 허용 + 사용 기록
                self.jump_attack_used = True
                self.state_machine.change_state(self.JumpAttack)
                return

            if special_attack:
                self.state_machine.change_state(self.SpecialAttack)
                return
            # 점프 중 이동 처리 (공격 입력 없으면 이동은 가능)
            self.dir = 0
            if left and not right:
                self.dir = self.face_dir = -1
            elif right and not left:
                self.dir = self.face_dir = 1
            return  # 점프 중이면 지상 상태 로직은 무시

            # (이하 지상 점프 시작 로직은 그대로 유지)
        if not guard and jump and self.jump_count > 0:
            self.jump_attack_used = False
            self.state_machine.change_state(self.Jump)
            return

        # 대시 입력
        if not guard:
            if dash:
                now = get_time()
                if now - self.last_dash_time >= self.dash_cooldown:
                    self.state_machine.change_state(self.Dash)
                    return
                else:
                    pass

        # 공격 입력 (지상)
        if not guard:
            if attack:
                self.state_machine.change_state(self.Attack)
                return
            elif attack2:
                self.state_machine.change_state(self.Attack2)
                return
            elif attack3:
                self.state_machine.change_state(self.Attack3)
                return
            elif special_attack:
                self.state_machine.change_state(self.SpecialAttack)
                return

        # 나머지 이동/가드 처리 (지상)
        if left and right:
            if guard:
                self.state_machine.change_state(self.Guard)
                self.dir = 0
            else:
                self.state_machine.change_state(self.IDLE)
                self.dir = 0

        elif left:
            if guard:
                self.state_machine.change_state(self.Guard)
                self.dir = 0
            else:
                self.state_machine.change_state(self.Run)
                self.dir = self.face_dir = -1

        elif right:
            if guard:
                self.state_machine.change_state(self.Guard)
                self.dir = 0
            else:
                self.state_machine.change_state(self.Run)
                self.dir = self.face_dir = 1
        else:
            if guard:
                self.state_machine.change_state(self.Guard)
                self.dir = 0
            else:
                self.state_machine.change_state(self.IDLE)
                self.dir = 0

    def update(self):
        # 평소 상태 업데이트
        self.state_machine.update()

        self._clamp_x_position()
        if not self.is_jumping:
            self.y = self.base_y

    def draw(self):
        self.state_machine.draw()
        draw_rectangle(*self.get_bb())

    def handle_event(self, event):
        # 키 입력 기록
        if event.type == SDL_KEYDOWN:
            if self.index == 1 and event.key in (SDLK_a, SDLK_d, SDLK_s, SDLK_k, SDLK_l, SDLK_j, SDLK_u, SDLK_i, SDLK_o):
                self.pressed_keys.add(event.key)
            elif self.index == 2 and event.key in (SDLK_LEFT, SDLK_RIGHT, SDLK_DOWN, SDLK_KP_2, SDLK_KP_3, SDLK_KP_1,SDLK_KP_4, SDLK_KP_5, SDLK_KP_6):
                self.pressed_keys.add(event.key)

        elif event.type == SDL_KEYUP:
            if self.index == 1 and event.key in (SDLK_a, SDLK_d, SDLK_s, SDLK_k, SDLK_l, SDLK_j, SDLK_u, SDLK_i, SDLK_o):
                self.pressed_keys.discard(event.key)
            elif self.index == 2 and event.key in (SDLK_LEFT, SDLK_RIGHT, SDLK_DOWN, SDLK_KP_2, SDLK_KP_3, SDLK_KP_1,SDLK_KP_4, SDLK_KP_5, SDLK_KP_6):
                self.pressed_keys.discard(event.key)

        self.state_machine.handle_state_event(('INPUT', event))
        self._update_state()

    def do_double_jump(self):
        # 더블 점프 시도 (외부에서 직접 호출)
        if self.jump_count <= 0:
            return False
        # 소모
        self.jump_count -= 1
        # 점프 물리값 설정
        self.is_jumping = True
        self.jump_velocity = self.jump_speed
        self.frame = 0
        # 버그 방지: 점프키 즉시 소비
        if self.index == 1:
            self.pressed_keys.discard(SDLK_k)
        else:
            self.pressed_keys.discard(SDLK_KP_2)
        return True

    def _clamp_x_position(self):
        self.x = max(30, min(1370, self.x))

    def get_pushbox_world(self):
        ox, oy, w, h = self.pushbox
        x1 = self.x + ox
        y1 = self.y + oy
        return (x1, y1, x1 + w, y1 + h)

    @staticmethod
    def box_intersect(a, b):
        ax1, ay1, ax2, ay2 = a
        bx1, by1, bx2, by2 = b
        return not (ax2 < bx1 or bx2 < ax1 or ay2 < by1 or by2 < ay1)

    def resolve_pushbox(self, other):
        if self.pushbox is None or other.pushbox is None:
            return

        A = self.get_pushbox_world()
        B = other.get_pushbox_world()

        if not self.box_intersect(A, B):
            return

        # 박스 중심 좌표
        ax = (A[0] + A[2]) / 2
        bx = (B[0] + B[2]) / 2

        # 겹치는 순간의 x축 오버랩 구하기
        overlap = min(A[2] - B[0], B[2] - A[0])

        # 두 캐릭터가 겹친 방향에 따라 밀기
        if ax < bx:
            self.x -= overlap / 2
            other.x += overlap / 2
        else:
            self.x += overlap / 2
            other.x -= overlap / 2

    def get_bb(self):
        return self.x - 20, self.y - 40, self.x + 20, self.y + 40

    def handle_collision(self, group, other):
        if group in ('player1:floor', 'player2:floor'):
            self.is_grounded = True
            self.y = self.base_y
            self.is_jumping = False
            self.jump_velocity = 0
            self.jump_count = 2

            if self.index == 1:
                self.pressed_keys.discard(SDLK_k)
            else:
                self.pressed_keys.discard(SDLK_KP_2)

            self._update_state()
            # JumpDownAttack 상태에서 땅에 닿으면 Idle로 복귀
            if isinstance(self.state_machine.cur_state, JumpDownAttack):
                self.state_machine.change_state(self.IDLE)
            return

        if group in ('player1:player2', 'player2:player1'):
            self.resolve_pushbox(other)

# =========================================================
# STATE CLASSES
# =========================================================

# Idle
idle_time_per_action = 0.5
idle_action_per_time = 1.0 / idle_time_per_action
idle_frames_per_action = 6
idle_frame_per_second = idle_frames_per_action * idle_action_per_time

idle_frame_data = [
    [18, 1119, 38, 53],
    [63, 1119, 48, 53],
    [118, 1119, 39, 52],
    [167, 1119, 37, 50],
    [214, 1119, 40, 52],
    [262, 1119, 37, 53],
]


class Idle:
    # ... (내용 생략)
    def __init__(self, boy):
        self.boy = boy

    def enter(self, e=None):
        self.boy.dir = 0
        self.boy.frame = 0

    def exit(self, e=None):
        pass

    def do(self):
        self.boy.frame = (self.boy.frame + idle_frame_per_second * game_framework.frame_time) % 6

    def draw(self):
        frame_int = int(self.boy.frame)
        x, y, w, h = idle_frame_data[frame_int]
        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, self.boy.x, self.boy.y, 80, 95)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', self.boy.x, self.boy.y, 80, 95)


# Run
pixel_per_meter = (10.0 / 0.3)
run_speed_kmph = 30.0
run_speed_mpm = (run_speed_kmph * 1000.0 / 60.0)
run_speed_mps = (run_speed_mpm / 60.0)
run_speed_pps = (run_speed_mps * pixel_per_meter)

run_time_per_action = 0.8
run_action_per_time = 1.0 / run_time_per_action
run_frames_per_action = 8
run_frame_per_second = run_frames_per_action * run_action_per_time

run_frame_data = [
    [15, 1055, 41, 54],
    [62, 1055, 61, 43],
    [129, 1055, 48, 52],
    [191, 1055, 38, 48],
    [240, 1055, 41, 51],
    [292, 1055, 59, 43],
    [356, 1055, 46, 52],
    [407, 1055, 41, 50]
]
class Run:
    # ... (내용 생략)
    def __init__(self, boy):
        self.boy = boy

    def enter(self, e=None):
        self.boy.frame = 0
        pass

    def exit(self, e=None):
        pass

    def do(self):
        self.boy.frame = (self.boy.frame + run_frame_per_second * game_framework.frame_time) % 8
        self.boy.x += self.boy.dir * run_speed_pps * game_framework.frame_time

    def draw(self):
        frame_int = int(self.boy.frame)
        x, y, w, h = run_frame_data[frame_int]
        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, self.boy.x, self.boy.y, 90, 80)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', self.boy.x, self.boy.y, 90, 80)


# Dash
dash_time_per_action = 0.3
dash_action_per_time = 1.0 / dash_time_per_action
dash_frames_per_action = 2
dash_frame_per_second = dash_frames_per_action * dash_action_per_time
dash_frame_data = [
    [253, 993, 65, 51],
    [327, 993, 60, 46],
]


class Dash:
    # ... (내용 생략)
    def __init__(self, boy):
        self.boy = boy

    def enter(self, e=None):
        self.boy.frame = 0
        self.boy.dash_start_time = get_time()
        self.boy.last_dash_time = get_time()
        # 대쉬 중 pushbox 제거
        self.boy.pushbox = None

    def exit(self, e=None):
        # pushbox 원래 값 복구
        self.boy.pushbox = (-20, -40, 40, 80)

        if self.boy.index == 1:
            self.boy.pressed_keys.discard(SDLK_l)
        else:
            self.boy.pressed_keys.discard(SDLK_KP_3)
        pass

    def do(self):
        dt = game_framework.frame_time

        self.boy.x += self.boy.face_dir * self.boy.dash_speed * dt

        self.boy.frame = (self.boy.frame + dash_frame_per_second * dt) % 2

        if get_time() - self.boy.dash_start_time >= self.boy.dash_duration:
            self.boy.state_machine.change_state(self.boy.IDLE)

    def draw(self):
        frame_int = int(self.boy.frame)
        x, y, w, h = dash_frame_data[frame_int]

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, self.boy.x, self.boy.y - 5, 100, 80)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', self.boy.x, self.boy.y - 5, 100, 80)



# Guard
guard_frame_data = [
    [15, 990, 41, 50],
    [64, 990, 46, 43],
    [114, 990, 46, 50],
]
class Guard:
    # ... (내용 생략)
    def __init__(self, boy):
        self.boy = boy
        self.state = 'enter'
        self.time = 0

    def enter(self, e=None):
        self.boy.dir = 0
        self.boy.frame = 0
        self.state = 'enter'
        self.time = get_time()

    def exit(self, e=None):
        pass

    def do(self):
        if self.state == 'enter':
            self.boy.frame = 0
            if get_time() - self.time > 0.12:
                self.state = 'hold'
        elif self.state == 'hold':
            self.boy.frame = 1

    def draw(self):
        frame_int = int(self.boy.frame)
        x, y, w, h = guard_frame_data[frame_int]
        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, self.boy.x, self.boy.y - 7, 90, 90)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', self.boy.x, self.boy.y - 7, 90, 90)


# Attack (지상 공격)
attack_time_per_action = 0.2
attack_action_per_time = 1.0 / attack_time_per_action
attack_frames_per_action = 3
attack_frame_per_second = attack_frames_per_action * attack_action_per_time

attack_frame_data = [
    [455, 648, 50, 50],
    [516, 648, 64, 48],
    [593, 648, 47, 49],
]
class Attack:
    # ... (내용 생략)
    def __init__(self, boy):
        self.boy = boy

    def enter(self, e):
        self.boy.frame = 0
        self.boy.dir = 0

    def exit(self, e):
        if self.boy.index == 1:
            self.boy.pressed_keys.discard(SDLK_j)
        else:
            self.boy.pressed_keys.discard(SDLK_KP_1)
        pass

    def do(self):
        dt = game_framework.frame_time

        forward_speed = 100
        self.boy.x += self.boy.face_dir * forward_speed * dt

        self.boy.frame += attack_frame_per_second * dt

        if self.boy.frame >= 3:
            self.boy.frame = 0
            self.boy.state_machine.change_state(self.boy.IDLE)
            return

    def draw(self):
        frame_int = int(self.boy.frame)
        x, y, w, h = attack_frame_data[frame_int]

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, self.boy.x + 10, self.boy.y - 5, 100, 80)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', self.boy.x - 10, self.boy.y - 5, 100, 80)

# UPAttack (지상 공격)
Attack2_time_per_action = 0.8
Attack2_action_per_time = 1.0 / Attack2_time_per_action
Attack2_frames_per_action = 8
Attack2_frame_per_second = Attack2_frames_per_action * Attack2_action_per_time
Attack2_frame_data = [
    [19, 243, 45, 42],
    [98, 243, 46, 49],
    [167, 243, 57, 47],
    [251, 243, 60, 64],
    [349, 243, 101, 102],
    [483, 243, 85, 95],
    [597, 243, 43, 51],
    [658, 243, 32, 53],
]
class Attack2:
    # ... (내용 생략)
    def __init__(self, boy):
        self.boy = boy

    def enter(self, e):
        self.boy.frame = 0
        self.boy.dir = 0

    def exit(self, e):
        if self.boy.index == 1:
            self.boy.pressed_keys.discard(SDLK_u)
        else:
            self.boy.pressed_keys.discard(SDLK_KP_4)
        pass

    def do(self):
        dt = game_framework.frame_time

        forward_speed = 100
        self.boy.x += self.boy.face_dir * forward_speed * dt

        self.boy.frame += Attack2_frame_per_second * dt

        if self.boy.frame >= 8:
            self.boy.frame = 0
            self.boy.state_machine.change_state(self.boy.IDLE)
            return

    def draw(self):
        frame_int = int(self.boy.frame)
        x, y, w, h = Attack2_frame_data[frame_int]

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, self.boy.x + 10, self.boy.y - 5, 100, 80)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', self.boy.x - 10, self.boy.y - 5, 100, 80)


# DownAttack (지상 공격)
Attack3_time_per_action = 0.8
Attack3_action_per_time = 1.0 / Attack3_time_per_action
Attack3_frames_per_action = 7
Attack3_frame_per_second = Attack3_frames_per_action * Attack3_action_per_time
Attack3_frame_data = [
    [22, 173, 93, 50],
    [132, 173, 82, 50],
    [234, 173, 97, 48],
    [347, 173, 93, 48],
    [458, 173, 93, 50],
    [576, 173, 51, 50],
    [640, 173, 32, 50],
]
class Attack3:
    # ... (내용 생략)
    def __init__(self, boy):
        self.boy = boy

    def enter(self, e):
        self.boy.frame = 0
        self.boy.dir = 0

    def exit(self, e):
        if self.boy.index == 1:
            self.boy.pressed_keys.discard(SDLK_i)
        else:
            self.boy.pressed_keys.discard(SDLK_KP_5)
        pass

    def do(self):
        dt = game_framework.frame_time

        forward_speed = 100
        self.boy.x += self.boy.face_dir * forward_speed * dt

        self.boy.frame += Attack3_frame_per_second * dt

        if self.boy.frame >= 7:
            self.boy.frame = 0
            self.boy.state_machine.change_state(self.boy.IDLE)
            return

    def draw(self):
        frame_int = int(self.boy.frame)
        x, y, w, h = Attack3_frame_data[frame_int]

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, self.boy.x + 10, self.boy.y - 5, 100, 80)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', self.boy.x - 10, self.boy.y - 5, 100, 80)



# Jump
jump_frame_data = [
    [70, 805, 33, 51],
    [251, 805, 36, 52],
]
class Jump:
    # ... (내용 생략)
    def __init__(self, boy):
        self.boy = boy

    def enter(self, e=None):
        if not self.boy.is_jumping:
            self.boy.is_jumping = True
            self.boy.frame = 0

            self.boy.jump_count -= 1
            self.boy.jump_velocity = self.boy.jump_speed
        else:
            self.boy.frame = 0

    def exit(self, e=None):
        pass

    def do(self):
        dt = game_framework.frame_time

        self.boy.y += self.boy.jump_velocity * dt
        self.boy.jump_velocity -= self.boy.gravity * dt

        self.boy.x += self.boy.dir * run_speed_pps * dt

        if self.boy.jump_velocity > 0:
            self.boy.frame = 0
        else:
            self.boy.frame = 1

        if self.boy.y <= self.boy.base_y and self.boy.is_jumping:
            self.boy.state_machine.change_state(self.boy.IDLE)

    def draw(self):
        frame_int = int(self.boy.frame)
        x, y, w, h = jump_frame_data[frame_int]
        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, self.boy.x, self.boy.y, 80, 95)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', self.boy.x, self.boy.y, 80, 95)


# JumpAttack (점프 공격)
jump_attack_time_per_action = 0.3
jump_attack_action_per_time = 1.0 / jump_attack_time_per_action
jump_attack_frames_per_action = 6
jump_attack_frame_per_second = jump_attack_frames_per_action * jump_attack_action_per_time

jump_attack_frame_data = [
    [22, 654, 37, 43],
    [73, 654, 53, 43],
    [134, 586, 48, 112],
    [195, 615, 44, 100],
    [254, 651, 51, 46],
    [318, 646, 32, 51],
]
class JumpAttack:
    # ... (내용 생략)
    def __init__(self, boy):
        self.boy = boy

    def enter(self, e):
        self.boy.frame = 0
        self.boy.gravity = 0
        self.boy.jump_velocity = 0

    def exit(self, e):
        self.boy.gravity = 2000

        if self.boy.index == 1:
            self.boy.pressed_keys.discard(SDLK_j)
        else:
            self.boy.pressed_keys.discard(SDLK_KP_1)
        pass

    def do(self):
        dt = game_framework.frame_time

        # 수직 운동 (점프 로직 유지)
        self.boy.y += self.boy.jump_velocity * dt
        self.boy.jump_velocity -= self.boy.gravity * dt

        # 수평 이동 (Run 상태 속도 적용)
        self.boy.x += self.boy.dir * run_speed_pps * dt

        # 프레임 증가 (1회 재생)
        self.boy.frame += jump_attack_frame_per_second * dt

        # 애니메이션 끝나면 점프 상태(Jump)로 복귀
        if self.boy.frame >= jump_attack_frames_per_action:
            self.boy.frame = 0
            if self.boy.is_jumping:
                self.boy.state_machine.change_state(self.boy.Jump)
            else:
                self.boy.state_machine.change_state(self.boy.IDLE)
            return

    def draw(self):
        frame_int = int(self.boy.frame)
        x, y, w, h = jump_attack_frame_data[frame_int]

        scale_w, scale_h = 100, 200

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, self.boy.x, self.boy.y-50, scale_w, scale_h)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', self.boy.x, self.boy.y-50, scale_w, scale_h)


# JumpDownAttack (점프 아래 공격)
jump_down_attack_time_per_action = 0.5
jump_down_attack_action_per_time = 1.0 / jump_down_attack_time_per_action
jump_down_attack_frames_per_action = 3
jump_down_attack_frame_per_second = jump_down_attack_frames_per_action * jump_down_attack_action_per_time

jump_down_attack_frame_data = [
    [202, 722, 60, 57],
    [269, 722, 59, 57],
    [339, 722, 51, 43],
]
class JumpDownAttack:
    def __init__(self, boy):
        self.boy = boy
        self.fall_speed = 600  # 강하 속도

    def enter(self, e):
        self.boy.frame = 0
        self.boy.jump_velocity = -self.fall_speed

    def exit(self, e):
        # 공격키와 아래키를 명시적으로 해제합니다.
        if self.boy.index == 1:
            self.boy.pressed_keys.discard(SDLK_j)
            self.boy.pressed_keys.discard(SDLK_s)
        else:
            self.boy.pressed_keys.discard(SDLK_KP_1)
            self.boy.pressed_keys.discard(SDLK_DOWN)
        pass

    def do(self):
        dt = game_framework.frame_time

        # 수직 운동 (설정된 빠른 속도로 하강)
        self.boy.y += self.boy.jump_velocity * dt

        # 수평 이동 (Run 상태 속도 적용)
        self.boy.x += self.boy.face_dir * run_speed_pps * dt * 3

        # 프레임 증가
        self.boy.frame += jump_down_attack_frame_per_second * dt

        # 애니메이션이 끝나면 마지막 프레임 유지
        if self.boy.frame >= jump_down_attack_frames_per_action:
            self.boy.frame = jump_down_attack_frames_per_action - 1

    def draw(self):
        frame_int = int(self.boy.frame)
        if frame_int >= jump_down_attack_frames_per_action:
            frame_int = jump_down_attack_frames_per_action - 1

        x, y, w, h = jump_down_attack_frame_data[frame_int]

        scale_w, scale_h = 120, 125

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, self.boy.x, self.boy.y, scale_w, scale_h)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', self.boy.x, self.boy.y, scale_w, scale_h)

# Special Attack
special_attack_time_per_action = 0.8
special_attack_action_per_time = 1.0 / special_attack_time_per_action
special_attack_frames_per_action = 13
special_attack_frame_per_second = special_attack_frames_per_action * special_attack_action_per_time

special_attack_frame_data = [
    [22, 98, 44, 51],
    [87, 98, 109, 54],
    [213, 98, 123, 52],
    [355, 98, 138, 54],
    [512, 98, 144, 54],
    [680, 98, 144, 51],
    [27, 21, 143, 51],
    [186, 21, 124, 54],
    [329, 21, 111, 50],
    [458, 21, 147, 50],
    [623, 21, 85, 39],
    [725, 21, 62, 50],
    [803, 21, 37, 47],
]
class SpecialAttack:
    # ... (내용 생략)
    def __init__(self, boy):
        self.boy = boy

    def enter(self, e):
        self.boy.frame = 0
        self.boy.dir = 0

    def exit(self, e):
        if self.boy.index == 1:
            self.boy.pressed_keys.discard(SDLK_o)
        else:
            self.boy.pressed_keys.discard(SDLK_KP_6)
        pass
        if self.boy.face_dir == 1:
            self.boy.x += 50
        else:
            self.boy.x -= 50

    def do(self):
        dt = game_framework.frame_time

        if self.boy.frame >= 8:
            forward_speed = 100
            self.boy.x += self.boy.face_dir * forward_speed * dt

        self.boy.frame += special_attack_frame_per_second * dt

        if self.boy.frame >= 13:
            self.boy.frame = 0
            if self.boy.is_jumping:
                self.boy.state_machine.change_state(self.boy.Jump)
                self.boy.jump_velocity = 0
            else:
                self.boy.state_machine.change_state(self.boy.IDLE)
            return

    def draw(self):
        frame_int = int(self.boy.frame)
        x, y, w, h = special_attack_frame_data[frame_int]

        if self.boy.face_dir == 1:
            if self.boy.frame >= 8:
                self.boy.image.clip_draw(x, y, w, h, self.boy.x + 100, self.boy.y - 5, 200, 80)
            else:
                self.boy.image.clip_draw(x, y, w, h, self.boy.x, self.boy.y - 5, 200, 80)

        else:
            if self.boy.frame >= 8:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', self.boy.x - 100, self.boy.y - 5, 200, 80)
            else:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', self.boy.x, self.boy.y - 5, 200, 80)
