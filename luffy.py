from pico2d import load_image
from sdl2 import SDL_KEYDOWN, SDL_KEYUP, SDLK_RIGHT, SDLK_LEFT, SDLK_d, SDLK_a

import game_framework
from state_machine import StateMachine

# event check functions
def right_down_1(e):
    return e[0] == 'INPUT' and e[1].type == SDL_KEYDOWN and e[1].key == SDLK_d
def right_up_1(e):
    return e[0] == 'INPUT' and e[1].type == SDL_KEYUP and e[1].key == SDLK_d
def left_down_1(e):
    return e[0] == 'INPUT' and e[1].type == SDL_KEYDOWN and e[1].key == SDLK_a
def left_up_1(e):
    return e[0] == 'INPUT' and e[1].type == SDL_KEYUP and e[1].key == SDLK_a

def right_down_2(e):
    return e[0] == 'INPUT' and e[1].type == SDL_KEYDOWN and e[1].key == SDLK_RIGHT
def right_up_2(e):
    return e[0] == 'INPUT' and e[1].type == SDL_KEYUP and e[1].key == SDLK_RIGHT
def left_down_2(e):
    return e[0] == 'INPUT' and e[1].type == SDL_KEYDOWN and e[1].key == SDLK_LEFT
def left_up_2(e):
    return e[0] == 'INPUT' and e[1].type == SDL_KEYUP and e[1].key == SDLK_LEFT

class Luffy:
    def __init__(self, index):
        self.x, self.y = 400, 90
        self.frame = 0
        self.face_dir = 1
        self.dir = 0
        self.index = index
        self.image = load_image('luffy_sprite.png')

        self.IDLE = Idle(self)
        self.Run = Run(self)

        if self.index == 1:
            self.state_machine = StateMachine(
                self.IDLE,
                {
                    self.IDLE : {right_up_1 : self.Run, left_up_1  : self.Run, left_down_1  : self.Run, right_down_1  : self.Run},
                    self.Run : {left_down_1  : self.IDLE, right_down_1  : self.IDLE, left_up_1  : self.IDLE, right_up_1  : self.IDLE},
                }
            )
        else:
            self.state_machine = StateMachine(
                self.IDLE,
                {
                    self.IDLE: {right_up_2: self.Run, left_up_2: self.Run, left_down_2: self.Run, right_down_2: self.Run},
                    self.Run: {left_down_2: self.IDLE, right_down_2: self.IDLE, left_up_2: self.IDLE, right_up_2: self.IDLE},
                }
            )


    def update(self):
        self.state_machine.update()

    def draw(self):
        self.state_machine.draw()

    def handle_event(self, event):
        self.state_machine.handle_state_event(('INPUT', event))
        pass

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

    def enter(self, e):
        self.boy.dir = 0

    def exit(self, e):
        pass

    def do(self):
        self.boy.frame = (self.boy.frame + idle_frame_per_second * game_framework.frame_time) % 6

    def draw(self):
        frame_int = int(self.boy.frame)
        frame_data = idle_frame_data[frame_int]

        x = frame_data[0]
        y = frame_data[1]
        w = frame_data[2]
        h = frame_data[3]

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(
                x, y, w, h,
                self.boy.x, self.boy.y,
                80, 95
            )
        else:
            self.boy.image.clip_composite_draw(
                x, y, w, h,
                0, 'h',
                self.boy.x, self.boy.y,
                80, 95
            )

pixel_per_meter = (10.0 / 0.3)        # 10 pixel 30 cm
run_speed_kmph = 30.0                  # Km / Hour
run_speed_mpm = (run_speed_kmph * 1000.0 / 60.0)
run_speed_mps = (run_speed_mpm / 60.0)
run_speed_pps = (run_speed_mps * pixel_per_meter)

run_time_per_action = 0.5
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

    def enter(self, e):
        if self.boy.index == 1:
            # P1 (index=1)일 때만 P1 전용 키 체크
            if right_down_1(e) or left_up_1(e):
                self.boy.dir = self.boy.face_dir = 1
            elif left_down_1(e) or right_up_1(e):
                self.boy.dir = self.boy.face_dir = -1

        elif self.boy.index == 2:
            # P2 (index=2)일 때만 P2 전용 키 체크
            if right_down_2(e) or left_up_2(e):
                self.boy.dir = self.boy.face_dir = 1
            elif left_down_2(e) or right_up_2(e):
                self.boy.dir = self.boy.face_dir = -1

    def exit(self, e):
        pass

    def do(self):
        self.boy.frame = (self.boy.frame + run_frame_per_second * game_framework.frame_time) % 8
        self.boy.x += self.boy.dir * run_speed_pps * game_framework.frame_time

    def draw(self):
        frame_int = int(self.boy.frame)
        frame_data = run_frame_data[frame_int]

        x = frame_data[0]
        y = frame_data[1]
        w = frame_data[2]
        h = frame_data[3]

        if self.boy.dir == 1:
            self.boy.image.clip_draw(
                x, y, w, h,
                self.boy.x, self.boy.y,
                90, 80
            )
        else:
            self.boy.image.clip_composite_draw(
                x, y, w, h,
                0, 'h',
                self.boy.x, self.boy.y,
                90, 80
            )