from pico2d import *
import title_mode as start_mode
import game_framework

WIDTH, HEIGHT = 1400, 900

open_canvas(WIDTH, HEIGHT)
game_framework.run(start_mode)
close_canvas()
