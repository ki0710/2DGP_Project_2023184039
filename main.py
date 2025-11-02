from pico2d import *
import select_mode as start_mode
import game_framework

W, H = 1400, 900

open_canvas(W, H)
game_framework.run(start_mode)
close_canvas()
