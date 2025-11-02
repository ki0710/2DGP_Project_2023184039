from pico2d import *

import title_mode
import game_framework
import game_world
from character1 import Character1
from character2 import Character2
from floor import Floor
from background import Background

player1 = None
player2 = None

def handle_events():
    event_list = get_events()
    for event in event_list:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            game_framework.change_mode(title_mode)

        if event.type == SDL_KEYDOWN or event.type == SDL_KEYUP:
            if event.key in (SDLK_a, SDLK_d, SDLK_w, SDLK_SPACE):
                player1.handle_event(event)

            elif event.key in (SDLK_LEFT, SDLK_RIGHT, SDLK_UP, SDLK_DOWN, SDLK_RETURN):
                player2.handle_event(event)


def init(*args):
    global player1, player2

    p1_char_name = args[0] if args and len(args) > 0 else "luffy"
    p2_char_name = args[1] if args and len(args) > 1 else "zoro"

    background = Background()
    game_world.add_object(background,0)

    floor = Floor()
    game_world.add_object(floor,1)

    if p1_char_name == "luffy" or p1_char_name == "zoro" or p1_char_name == "sanji" or p1_char_name == "usopp":
        player1 = Character1()
    elif p1_char_name == "naruto" or p1_char_name == "naruto2" or p1_char_name == "kakasi" or p1_char_name == "gaara":
        player1 = Character2()
    player1.x, player1.y = 300, 90
    player1.face_dir = 1  # 오른쪽 (right)
    game_world.add_object(player1, 1)

    if p2_char_name == "luffy" or p2_char_name == "zoro" or p2_char_name == "sanji" or p2_char_name == "usopp":
        player2 = Character1()
    elif p2_char_name == "naruto" or p2_char_name == "naruto2" or p2_char_name == "kakasi" or p2_char_name == "gaara":
        player2 = Character2()
    player2.x, player2.y = 1000, 90
    player2.face_dir = -1  # 왼쪽 (left)
    game_world.add_object(player2, 1)

def finish():
    game_world.clear()

def update():
    game_world.update()


def draw():
    clear_canvas()
    game_world.render()
    update_canvas()

def pause():
    pass

def resume():
    pass
