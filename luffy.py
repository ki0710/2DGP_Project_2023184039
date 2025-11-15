from pico2d import load_image, get_time
from sdl2 import *
import game_framework
from state_machine import StateMachine

# --- 키 입력 감지 함수
def down_up_1(e): return e[0] == 'INPUT' and e[1].type == SDL_KEYUP and e[1].key == SDLK_s
def down_up_2(e): return e[0] == 'INPUT' and e[1].type == SDL_KEYUP and e[1].key == SDLK_DOWN
def time_out(e): return e[0] == 'TIMEOUT'
def l_up(e): return e[0] == 'INPUT' and e[1].type == SDL_KEYUP and e[1].key == SDLK_l
def kp_3_up(e): return e[0] == 'INPUT' and e[1].type == SDL_KEYUP and e[1].key == SDLK_KP_3

class Luffy:
    def __init__(self, index):
        self.x, self.y = 400, 90
        self.frame = 0
        self.face_dir = 1
        self.dir = 0
        self.index = index
        self.can_dash = True
        self.last_dash_time = 0
        self.dash_cooldown = 0.4
        self.image = load_image('luffy_sprite.png')

        # 눌린 키 상태 저장
        self.pressed_keys = set()

        # 상태 객체 생성
        self.IDLE = Idle(self)
        self.Run = Run(self)
        self.Guard = Guard(self)
        self.Guard_exit = Guard_exit(self)
        self.Dash = Dash(self)

        # 규칙 비워두고 수동 전환
        if index == 1:
            self.state_machine = StateMachine(self.IDLE, {
                self.IDLE : {},
                self.Run : {},
                self.Guard : {down_up_1 : self.Guard_exit},
                self.Guard_exit : {time_out : self.IDLE},
                self.Dash : { time_out : self.IDLE },
            })
        else: #index == 2:
            self.state_machine = StateMachine(self.IDLE, {
                self.IDLE: {},
                self.Run: {},
                self.Guard: {down_up_2: self.Guard_exit},
                self.Guard_exit: {time_out: self.IDLE},
                self.Dash : { time_out : self.IDLE },
            })

    def update(self):
        self.state_machine.update()
        self._clamp_x_position()

    def _clamp_x_position(self):
        min_x = 30
        max_x = 1370
        # 위치 제한
        if self.x < min_x:
            self.x = min_x
        elif self.x > max_x:
            self.x = max_x

    def draw(self):
        self.state_machine.draw()
    # dash 기능 함수
    def can_use_dash(self):
        if self.can_dash:
            return True

        if get_time() - self.last_dash_time > self.dash_cooldown:
            self.can_dash = True
            return True

        return False

    def handle_event(self, event):
        # 방향키 입력 갱신
        if event.type == SDL_KEYDOWN:
            if self.index == 1 and event.key in (SDLK_a, SDLK_d, SDLK_s, SDLK_l):
                self.pressed_keys.add(event.key)
            elif self.index == 2 and event.key in (SDLK_LEFT, SDLK_RIGHT, SDLK_DOWN, SDLK_KP_3):
                self.pressed_keys.add(event.key)
        elif event.type == SDL_KEYUP:
            if self.index == 1 and event.key in (SDLK_a, SDLK_d, SDLK_s, SDLK_l):
                self.pressed_keys.discard(event.key)
            elif self.index == 2 and event.key in (SDLK_LEFT, SDLK_RIGHT, SDLK_DOWN, SDLK_KP_3):
                self.pressed_keys.discard(event.key)
        # 키 상태에 따라 상태 전환
        self._update_state()

        self.state_machine.handle_state_event(('INPUT', event))

    def _update_state(self):
        # 현재 눌린 키 상태 판단
        if self.index == 1: #1p
            left = SDLK_a in self.pressed_keys
            right = SDLK_d in self.pressed_keys
            guard = SDLK_s in self.pressed_keys
            dash = SDLK_l in self.pressed_keys
        else:               #2p
            left = SDLK_LEFT in self.pressed_keys
            right = SDLK_RIGHT in self.pressed_keys
            guard = SDLK_DOWN in self.pressed_keys
            dash = SDLK_KP_3 in self.pressed_keys

        is_guard_state = isinstance(self.state_machine.cur_state, Guard)

        # 전환 로직
        if not is_guard_state:
            if dash:
                if self.can_use_dash():
                    self.can_dash = False
                    self.last_dash_time = get_time()
                    self.state_machine.change_state(self.Dash)
                    return

            if left and right:
                self.state_machine.change_state(self.IDLE)
                self.dir = 0
            elif left:
                self.state_machine.change_state(self.Run)
                self.dir = self.face_dir = -1
            elif right:
                self.state_machine.change_state(self.Run)
                self.dir = self.face_dir = 1
            else:
                self.state_machine.change_state(self.IDLE)
                self.dir = 0

        if guard:
            self.state_machine.change_state(self.Guard)
            self.dir = 0
            return


# --- Idle 상태 ---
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
    def __init__(self, boy):
        self.boy = boy

    def enter(self, e=None):
        self.boy.dir = 0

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

# --- Guard 상태 ---
guard_frame_data = [
    [15, 990, 41, 50],
    [64, 990, 46, 43],
    [114, 990, 46, 50],
]
class Guard:
    def __init__(self, boy):
        self.boy = boy
        self.state = 'enter'  # enter / hold / exit
        self.time = 0

    def enter(self, e=None):
        self.boy.dir = 0
        self.state = 'enter'
        self.time = get_time()

    def exit(self, e=None):
        pass

    def do(self):
        # enter 모션
        if self.state == 'enter':
            self.boy.frame = 0
            if get_time() - self.time > 0.12:
                self.state = 'hold'
        # hold 모션
        elif self.state == 'hold':
            self.boy.frame = 1

    def draw(self):
        frame_int = int(self.boy.frame)
        x, y, w, h = guard_frame_data[frame_int]
        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, self.boy.x, self.boy.y-7, 90, 90)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', self.boy.x, self.boy.y-7, 90, 90)

guard_exit_frame_data = [
    [114, 990, 46, 50],
]
class Guard_exit:
    def __init__(self, boy):
        self.boy = boy
        self.time = 0

    def enter(self, e=None):
        self.boy.dir = 0
        self.time = get_time()

    def exit(self, e=None):
        pass

    def do(self):
        self.boy.frame = 0
        if get_time() - self.time > 0.1:
            self.boy.state_machine.handle_state_event(('TIMEOUT', None))
        pass

    def draw(self):
        frame_int = int(self.boy.frame)
        x, y, w, h = guard_exit_frame_data[frame_int]
        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, self.boy.x, self.boy.y-7, 90, 90)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', self.boy.x, self.boy.y-7, 90, 90)

# --- Run 상태 ---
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
    def __init__(self, boy):
        self.boy = boy

    def enter(self, e=None):
        pass  # 방향은 _update_state에서 이미 처리됨

    def exit(self, e=None):
        pass

    def do(self):
        self.boy.frame = (self.boy.frame + run_frame_per_second * game_framework.frame_time) % 8
        self.boy.x += self.boy.dir * run_speed_pps * game_framework.frame_time

    def draw(self):
        frame_int = int(self.boy.frame)
        x, y, w, h = run_frame_data[frame_int]
        if self.boy.dir == 1:
            self.boy.image.clip_draw(x, y, w, h, self.boy.x, self.boy.y, 90, 80)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', self.boy.x, self.boy.y, 90, 80)

# --- dash 상태 ---
pixel_per_meter = (10.0 / 0.3)
dash_speed_kmph = 200.0
dash_speed_mpm = (dash_speed_kmph * 1000.0 / 60.0)
dash_speed_mps = (dash_speed_mpm / 60.0)
dash_speed_pps = (dash_speed_mps * pixel_per_meter)

dash_time_per_action = 0.3
dash_action_per_time = 1.0 / dash_time_per_action
dash_frames_per_action = 2
dash_frame_per_second = dash_frames_per_action * dash_action_per_time
dash_frame_data = [
    [253, 990, 65, 46],
    [327, 990, 60, 46],
]

class Dash:
    def __init__(self, boy):
        self.boy = boy
        self.time = 0

    def enter(self, e):
        self.time = get_time()
        self.boy.frame = 0
        if self.boy.index == 1:
            if SDLK_d in self.boy.pressed_keys:
                self.boy.dir = self.boy.face_dir = 1
            elif SDLK_a in self.boy.pressed_keys:
                self.boy.dir = self.boy.face_dir = -1
        else:
            if SDLK_RIGHT in self.boy.pressed_keys:
                self.boy.dir = self.boy.face_dir = 1
            elif SDLK_LEFT in self.boy.pressed_keys:
                self.boy.dir = self.boy.face_dir = -1

    def exit(self, e):
        self.boy.dir = 0
        pass

    def do(self):
        self.boy.frame = (self.boy.frame + dash_frame_per_second * game_framework.frame_time) % 2
        self.boy.x += self.boy.face_dir * dash_speed_pps * game_framework.frame_time

        if get_time() - self.time > 0.25:
            self.boy.state_machine.handle_state_event(('TIMEOUT', None))

    def draw(self):
        frame_int = int(self.boy.frame)
        x, y, w, h = dash_frame_data[frame_int]

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h,self.boy.x, self.boy.y-5,90, 80)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h,0, 'h',self.boy.x, self.boy.y-5,90, 80)