from pico2d import *
import game_framework
import play_mode

background = None
logo_o = None
logo_n = None
logo_vs = None
logo_start = None
logo_controls = None
logo_exit = None
selected_menu = 0 # 0: 게임 시작, 1: 게임 종료
W, H = 1400, 900

def init():
    global background,logo_o, logo_n,logo_vs, title_font, selected_menu

    background = load_image('background_title.png')
    logo_o = load_image('logo_onpiece.png')
    logo_n = load_image('logo_naruto.png')
    logo_vs = load_image('logo_vs.png')
    logo_start = load_image('logo_start.png')
    logo_controls = load_image('logo_controls.png')
    logo_exit = load_image('logo_exit.png')

def finish():
    global background,logo_o, logo_n,logo_vs
    del background
    del logo_o
    del logo_n
    del logo_vs
    del logo_start
    del logo_controls
    del logo_exit

def update():
    pass

def draw():
    clear_canvas()

    background.draw(W/2, H/2)
    logo_o.draw(W // 4, H - 200, 450, 450)
    logo_n.draw(W * 3 // 4, H - 200, 400, 300)
    logo_vs.draw(W // 2 + 20 , H - 200, 250, 250)
    # '게임 시작'
    color_play = (255, 255, 0) if selected_menu == 0 else (255, 255, 255)  # 선택 시 노란색
    title_font.draw(W / 2 - 200, H / 2, "game start", color_play)
    # '게임 종료'
    color_exit = (255, 255, 0) if selected_menu == 1 else (255, 255, 255)
    title_font.draw(W / 2 - 200 , H / 2 - 100, "exit", color_exit)

    update_canvas()
    pass

def handle_events():
    global selected_menu

    event_list = get_events()
    for event in event_list:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            game_framework.quit()

        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_UP:
                # 메뉴 선택 위로 (0과 1 사이 순환)
                selected_menu = (selected_menu - 1) % 2
            elif event.key == SDLK_DOWN:
                # 메뉴 선택 아래로
                selected_menu = (selected_menu + 1) % 2
            elif event.key == SDLK_RETURN or event.key == SDLK_SPACE:  # Enter 또는 Space 키
                if selected_menu == 0:
                    game_framework.change_mode(play_mode)
                elif selected_menu == 1:
                    game_framework.quit()


def pause():
    pass

def resume():
    pass
