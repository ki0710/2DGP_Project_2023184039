from pico2d import load_image
from sdl2 import SDL_KEYDOWN, SDL_KEYUP, SDLK_RIGHT, SDLK_LEFT, SDLK_d, SDLK_a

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


class Character2:
    def __init__(self, index):
        self.x, self.y = 400, 90
        self.frame = 0
        self.face_dir = 1
        self.dir = 0
        self.index = index
        self.image = load_image('animation2_sheet.png')

        self.IDLE = Idle(self)
        self.Run = Run(self)

        if self.index == 1:
            self.state_machine = StateMachine(
                self.IDLE,
                {
                    self.IDLE: {right_up_1: self.Run, left_up_1: self.Run, left_down_1: self.Run,
                                right_down_1: self.Run},
                    self.Run: {left_down_1: self.IDLE, right_down_1: self.IDLE, left_up_1: self.IDLE,
                               right_up_1: self.IDLE},
                }
            )
        else:
            self.state_machine = StateMachine(
                self.IDLE,
                {
                    self.IDLE: {right_up_2: self.Run, left_up_2: self.Run, left_down_2: self.Run,
                                right_down_2: self.Run},
                    self.Run: {left_down_2: self.IDLE, right_down_2: self.IDLE, left_up_2: self.IDLE,
                               right_up_2: self.IDLE},
                }
            )

    def update(self):
        self.state_machine.update()

    def draw(self):
        self.state_machine.draw()

    def handle_event(self, event):
        self.state_machine.handle_state_event(('INPUT', event))
        pass


class Idle:
    def __init__(self, boy):
        self.boy = boy

    def enter(self, e):
        self.boy.dir = 0

    def exit(self, e):
        pass

    def do(self):
        self.boy.frame = (self.boy.frame + 1) % 8

    def draw(self):
        if self.boy.face_dir == 1:  # right
            self.boy.image.clip_draw(self.boy.frame * 100, 300, 100, 100, self.boy.x, self.boy.y)
        else:  # face_dir == -1: # left
            self.boy.image.clip_draw(self.boy.frame * 100, 200, 100, 100, self.boy.x, self.boy.y)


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
        self.boy.frame = (self.boy.frame + 1) % 8
        self.boy.x += self.boy.dir * 5

    def draw(self):
        if self.boy.face_dir == 1:  # right
            self.boy.image.clip_draw(self.boy.frame * 100, 100, 100, 100, self.boy.x, self.boy.y)
        else:  # face_dir == -1: # left
            self.boy.image.clip_draw(self.boy.frame * 100, 0, 100, 100, self.boy.x, self.boy.y)