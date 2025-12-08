from pico2d import *
import game_framework
import select_map_mode
import play_mode
import common

W, H = 1400, 900

background = None
p1 = None
p2 = None
vs = None

time = 0
duration = 2.5  # VS 화면 유지 시간

def open(char1, char2, maps):
    global p1, p2, background, vs, p1_char, p2_char, map_name, time, duration

    p1_char = char1
    p2_char = char2
    map_name = maps

    background = load_image("background_select.png")
    p1 = load_image(f"{p1_char}_vs.png")
    p2 = load_image(f"{p2_char}_vs.png")
    vs = load_image("logo_vs.png")

def init():
    pass

def finish():
    global p1, p2, background, vs

    del p1, p2, background, vs

def update():
    global time, duration

    time += game_framework.frame_time
    if time >= duration:
        game_framework.change_mode(play_mode, p1_char, p2_char, map_name)

def draw():
    clear_canvas()

    background.draw(W // 2, H // 2)
    p1.draw(350, 400, 250, 250)
    p2.draw(930, 400, 250, 250)
    vs.draw(640, 400, 200, 200)


    update_canvas()

def handle_events():
    events = get_events()
    for e in events:
        if e.type == SDL_QUIT:
            game_framework.quit()
        elif e.type == SDL_KEYDOWN and e.key == SDLK_ESCAPE:
            game_framework.quit()


