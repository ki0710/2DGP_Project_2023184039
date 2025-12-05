import time
frame_time = 0.0
time_scale = 1.0

running = None
stack = None

def change_mode(mode, *arg):
    global stack
    if (len(stack) > 0):
        # execute the current mode's finish function
        stack[-1].finish()
        # remove the current mode
        stack.pop()
    stack.append(mode)
    mode.open(*arg)


def push_mode(mode, *arg):
    global stack
    if (len(stack) > 0):
        stack[-1].pause()
    stack.append(mode)
    mode.open(*arg)


def pop_mode():
    global stack
    if (len(stack) > 0):
        # execute the current mode's finish function
        stack[-1].finish()
        # remove the current mode
        stack.pop()

    # execute resume function of the previous mode
    if (len(stack) > 0):
        stack[-1].resume()


def quit():
    global running
    running = False


def run(start_mode, *arg):
    global running, stack, frame_time, time_scale
    running = True
    stack = [start_mode]
    start_mode.open(*arg)

    # 이전 프레임 시간 기록
    prev_time = time.time()

    while running:
        # 1) 실제로 지난 시간 (초) 계산
        now = time.time()
        raw_dt = now - prev_time
        prev_time = now

        # 2) 슬로모션 배율 적용
        frame_time = raw_dt * time_scale

        # 3) 게임 루프
        stack[-1].handle_events()
        stack[-1].update()
        stack[-1].draw()

        # (선택) FPS 보고 싶으면
        # if frame_time > 0:
        #     frame_rate = 1.0 / frame_time
        #     print(f'Frame Time: {frame_time:.4f} seconds, Frame Rate: {frame_rate:.2f} FPS')

    # repeatedly delete the top of the stack
    while (len(stack) > 0):
        stack[-1].finish()
        stack.pop()