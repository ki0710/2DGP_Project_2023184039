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
duration = 5  # VS 화면 유지 시간

def open(char1, char2, maps):
    global p1, p2, background, vs, p1_char, p2_char, map_name, time, duration

    p1_char = char1
    p2_char = char2
    map_name = maps

    background = load_image("background_vs.png")
    p1 = load_image(f"{p1_char}_vs.png")
    p2 = load_image(f"{p2_char}_vs.png")
    vs = load_image("icon_vs.png")

def init():
    pass

def finish():
    global p1, p2, background, vs, time
    del p1, p2, background, vs

    time = 0

def update():
    global time, duration

    time += game_framework.frame_time
    if time >= duration:
        game_framework.change_mode(play_mode, p1_char, p2_char, map_name)

def draw():
    clear_canvas()

    background.draw(W // 2, H // 2)

    if p1_char == 'luffy':
        p1.draw(350, 400, 400, 650)
    elif p1_char == 'zoro':
        p1.draw(350, 400, 450, 650)
    elif p1_char == 'sanji':
        p1.draw(350, 450, 400, 650)
    elif p1_char == 'usopp':
        p1.draw(350, 450, 600, 650)
    elif p1_char == 'naruto':
        p1.draw(350, 550, 600, 950)
    elif p1_char == 'naruto2':
        p1.draw(350, 450, 450, 600)
    elif p1_char == 'kakasi':
        p1.draw(350, 400, 500, 600)
    else:
        p1.draw(350, 400, 400, 650)


    if p2_char == 'luffy':
        p2.draw(1100, 400, 400, 650)
    elif p2_char == 'zoro':
        p2.draw(1100, 400, 450, 650)
    elif p2_char == 'sanji':
        p2.draw(1100, 450, 400, 650)
    elif p2_char == 'usopp':
        p2.draw(1100, 450, 600, 650)
    elif p2_char == 'naruto':
        p2.draw(1100, 550, 600, 950)
    elif p2_char == 'naruto2':
        p2.draw(1100, 450, 450, 600)
    elif p2_char == 'kakasi':
        p2.draw(1100, 400, 500, 600)
    else:
        p2.draw(1100, 400, 350, 650)

    alert = (int(get_time()) % 2 == 0)
    if not alert:
        vs.draw(W // 2, H // 2, 400, 300)


    update_canvas()

def handle_events():
    events = get_events()
    for e in events:
        if e.type == SDL_QUIT:
            game_framework.quit()
        elif e.type == SDL_KEYDOWN and e.key == SDLK_ESCAPE:
            game_framework.quit()


