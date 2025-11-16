from pico2d import *

import title_mode
import game_framework
import game_world
from luffy import Luffy
from zoro import Zoro
from sanji import Sanji
from usopp import Usopp
from naruto import Naruto
from naruto2 import Naruto2
from kakasi import Kakasi
from gaara import Gaara
from floor import Floor_1, Floor_2, Floor_3, Floor_4, Floor_5
from background import Background_1, Background_2, Background_3, Background_4, Background_5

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
                player1.handle_event(event)
                player2.handle_event(event)

def open(*args):
    global player1, player2, background, floor

    map_name = args[2] if args and len(args) > 0 else "colosseum"

    if map_name == "colosseum":
        background = Background_1()
        game_world.add_object(background, 0)
        floor = Floor_1()
        game_world.add_object(floor, 1)
        game_world.add_collision_pair('player1:floor', None, floor)
        game_world.add_collision_pair('player2:floor', None, floor)

    elif map_name == "drum":
        background = Background_2()
        game_world.add_object(background, 0)
        floor = Floor_2()
        game_world.add_object(floor, 1)
        game_world.add_collision_pair('player1:floor', None, floor)
        game_world.add_collision_pair('player2:floor', None, floor)

    elif map_name == "marinpord":
        background = Background_3()
        game_world.add_object(background, 0)
        floor = Floor_3()
        game_world.add_object(floor, 1)
        game_world.add_collision_pair('player1:floor', None, floor)
        game_world.add_collision_pair('player2:floor', None, floor)

    elif map_name == "valley":
        background = Background_4()
        game_world.add_object(background, 0)
        floor = Floor_4()
        game_world.add_object(floor, 1)
        game_world.add_collision_pair('player1:floor', None, floor)
        game_world.add_collision_pair('player2:floor', None, floor)

    elif map_name == "village":
        background = Background_5()
        game_world.add_object(background, 0)
        floor = Floor_5()
        game_world.add_object(floor, 1)
        game_world.add_collision_pair('player1:floor', None, floor)
        game_world.add_collision_pair('player2:floor', None, floor)

    p1_char_name = args[0] if args and len(args) > 0 else "luffy"
    p2_char_name = args[1] if args and len(args) > 1 else "luffy"

    if p1_char_name == "luffy":
        player1 = Luffy(index=1)
        player1.x, player1.y = 300, 89
        player1.face_dir = 1  # 오른쪽 (right)
        game_world.add_object(player1, 1)
        game_world.add_collision_pair('player1:player2', player1, None)
        game_world.add_collision_pair('player1:floor', player1, None)

    elif p1_char_name == "zoro":
        player1 = Zoro(index=1)
        player1.x, player1.y = 300, 90
        player1.face_dir = 1  # 오른쪽 (right)
        game_world.add_object(player1, 1)
        game_world.add_collision_pair('player1:player2', player1, None)
        game_world.add_collision_pair('player1:floor', player1, None)

    elif p1_char_name == "sanji":
        player1 = Sanji(index=1)
        player1.x, player1.y = 300, 90
        player1.face_dir = 1  # 오른쪽 (right)
        game_world.add_object(player1, 1)
        game_world.add_collision_pair('player1:player2', player1, None)
        game_world.add_collision_pair('player1:floor', player1, None)

    elif p1_char_name == "usopp":
        player1 = Usopp(index=1)
        player1.x, player1.y = 300, 87
        player1.face_dir = 1  # 오른쪽 (right)
        game_world.add_object(player1, 1)
        game_world.add_collision_pair('player1:player2', player1, None)
        game_world.add_collision_pair('player1:floor', player1, None)

    elif p1_char_name == "naruto":
        player1 = Naruto(index=1)
        player1.x, player1.y = 300, 85
        player1.face_dir = 1  # 오른쪽 (right)
        game_world.add_object(player1, 1)
        game_world.add_collision_pair('player1:player2', player1, None)
        game_world.add_collision_pair('player1:floor', player1, None)

    elif p1_char_name == "naruto2":
        player1 = Naruto2(index=1)
        player1.x, player1.y = 300, 93
        player1.face_dir = 1  # 오른쪽 (right)
        game_world.add_object(player1, 1)
        game_world.add_collision_pair('player1:player2', player1, None)
        game_world.add_collision_pair('player1:floor', player1, None)

    elif p1_char_name == "kakasi":
        player1 = Kakasi(index=1)
        player1.x, player1.y = 300, 87
        player1.face_dir = 1  # 오른쪽 (right)
        game_world.add_object(player1, 1)
        game_world.add_collision_pair('player1:player2', player1, None)
        game_world.add_collision_pair('player1:floor', player1, None)

    elif p1_char_name == "gaara":
        player1 = Gaara(index=1)
        player1.x, player1.y = 300, 86
        player1.face_dir = 1  # 오른쪽 (right)
        game_world.add_object(player1, 1)
        game_world.add_collision_pair('player1:player2', player1, None)
        game_world.add_collision_pair('player1:floor', player1, None)

    if p2_char_name == "luffy":
        player2 = Luffy(index=2)
        player2.x, player2.y = 1000, 89
        player2.face_dir = -1  # 왼쪽 (left)
        game_world.add_object(player2, 1)
        game_world.add_collision_pair('player1:player2', None, player2)
        game_world.add_collision_pair('player2:floor', player2, None)

    elif p2_char_name == "zoro":
        player2 = Zoro(index=2)
        player2.x, player2.y = 1000, 90
        player2.face_dir = -1  # 왼쪽 (left)
        game_world.add_object(player2, 1)
        game_world.add_collision_pair('player1:player2', None, player2)
        game_world.add_collision_pair('player2:floor', player2, None)

    elif p2_char_name == "sanji":
        player2 = Sanji(index=2)
        player2.x, player2.y = 1000, 90
        player2.face_dir = -1  # 왼쪽 (left)
        game_world.add_object(player2, 1)
        game_world.add_collision_pair('player1:player2', None, player2)
        game_world.add_collision_pair('player2:floor', player2, None)

    elif p2_char_name == "usopp":
        player2 = Usopp(index=2)
        player2.x, player2.y = 1000, 87
        player2.face_dir = -1  # 왼쪽 (left)
        game_world.add_object(player2, 1)
        game_world.add_collision_pair('player1:player2', None, player2)
        game_world.add_collision_pair('player2:floor', player2, None)

    elif p2_char_name == "naruto":
        player2 = Naruto(index=2)
        player2.x, player2.y = 1000, 85
        player2.face_dir = -1  # 왼쪽 (left)
        game_world.add_object(player2, 1)
        game_world.add_collision_pair('player1:player2', None, player2)
        game_world.add_collision_pair('player2:floor', player2, None)

    elif p2_char_name == "naruto2":
        player2 = Naruto2(index=2)
        player2.x, player2.y = 1000, 93
        player2.face_dir = -1  # 왼쪽 (left)
        game_world.add_object(player2, 1)
        game_world.add_collision_pair('player1:player2', None, player2)
        game_world.add_collision_pair('player2:floor', player2, None)

    elif p2_char_name == "kakasi":
        player2 = Kakasi(index=2)
        player2.x, player2.y = 1000, 87
        player2.face_dir = -1  # 왼쪽 (left)
        game_world.add_object(player2, 1)
        game_world.add_collision_pair('player1:player2', None, player2)
        game_world.add_collision_pair('player2:floor', player2, None)

    elif p2_char_name == "gaara":
        player2 = Gaara(index=2)
        player2.x, player2.y = 1000, 86
        player2.face_dir = -1  # 왼쪽 (left)
        game_world.add_object(player2, 1)
        game_world.add_collision_pair('player1:player2', None, player2)
        game_world.add_collision_pair('player2:floor', player2, None)

def init(*args):
    game_world.add_collision_pair('player1:player2', player1, player2)
    game_world.add_collision_pair('player1:floor', player1, floor)
    game_world.add_collision_pair('player2:floor', player2, floor)
    pass

def finish():
    game_world.clear()

def update():
    game_world.update()
    game_world.handle_collisions()

def draw():
    clear_canvas()
    game_world.render()
    update_canvas()

def pause():
    pass

def resume():
    pass
