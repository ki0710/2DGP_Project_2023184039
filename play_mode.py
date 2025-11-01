from pico2d import *

import title_mode
import game_framework
import game_world
from boy import Boy
from floor import Floor
from background import Background


def handle_events():
    event_list = get_events()
    for event in event_list:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            game_framework.change_mode(title_mode)
        else:
            boy.handle_event(event)


def init():
    global boy

    background = Background()
    game_world.add_object(background,0)

    floor = Floor()
    game_world.add_object(floor,1)

    boy = Boy()
    game_world.add_object(boy,1)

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
