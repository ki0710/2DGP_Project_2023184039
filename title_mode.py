from pico2d import *
import game_framework
import select_character_mode

background = None
logo_o = None
logo_n = None
logo_vs = None
logo_start = None
logo_controls = None
logo_exit = None
logo_start2 = None
logo_controls2 = None
logo_exit2 = None
image_controls = None

show_controls = False
selected_menu = 0 # 0: 게임 시작, 1: 게임 종료
W, H = 1400, 900

def init():
    global background,logo_o, logo_n,logo_vs,logo_start, logo_exit, logo_controls, logo_start2, logo_controls2, logo_exit2, image_controls

    background = load_image('background_title.png')
    logo_o = load_image('logo_onpiece.png')
    logo_n = load_image('logo_naruto.png')
    logo_vs = load_image('logo_vs.png')
    logo_start = load_image('logo_start.png')
    logo_controls = load_image('logo_controls.png')
    logo_exit = load_image('logo_exit.png')
    logo_start2 = load_image('logo_start2.png')
    logo_controls2 = load_image('logo_controls2.png')
    logo_exit2 = load_image('logo_exit2.png')
    image_controls = load_image('key_set.png')

def finish():
    global background,logo_o, logo_n,logo_vs,logo_start, logo_exit, logo_controls, logo_start2, logo_controls2, logo_exit2,image_controls
    del background, image_controls
    del logo_o, logo_n, logo_vs
    del logo_start, logo_controls, logo_exit
    del logo_start2, logo_controls2, logo_exit2

def update():
    pass

def draw():
    clear_canvas()

    background.draw(W/2, H/2)
    logo_o.draw(W // 4 - 50, H - 150, 500, 500)
    logo_n.draw(W * 3 // 4 + 50, H - 250, 450, 350)
    logo_vs.draw(W // 2 + 20 , H - 200, 250, 250)
    # '게임 시작'
    if selected_menu == 0:
        logo_start.draw(W / 2, H / 2, 450, 450)
    else:
        logo_start2.draw(W / 2, H / 2, 350, 350)
    # '조작법'
    if selected_menu == 1:
        logo_controls.draw(W / 2, H / 2 - 150, 550, 500)
    else:
        logo_controls2.draw(W / 2, H / 2 - 150, 450, 400)
    # '게임 종료'
    if selected_menu == 2:
        logo_exit.draw(W / 2, H / 2 - 300, 450, 400)
    else:
        logo_exit2.draw(W / 2, H / 2 - 300, 350, 300)

    if show_controls:
        image_controls.draw(1000, 250, 700, 400)

    update_canvas()
    pass

def handle_events():
    global selected_menu, show_controls

    event_list = get_events()
    for event in event_list:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            if show_controls:
                show_controls = False
            else:
                game_framework.quit()
        if not show_controls:
            if event.type == SDL_KEYDOWN:
                if event.key == SDLK_UP or event.key == SDLK_w:
                    # 메뉴 선택 위로 (0과 1 사이 순환)
                    selected_menu = (selected_menu - 1) % 3
                elif event.key == SDLK_DOWN or event.key == SDLK_s:
                    # 메뉴 선택 아래로
                    selected_menu = (selected_menu + 1) % 3

                elif event.key == SDLK_RETURN or event.key == SDLK_SPACE:  # Enter 또는 Space 키
                    if selected_menu == 0:
                        game_framework.change_mode(select_character_mode)
                    elif selected_menu == 1:
                        show_controls = True
                    elif selected_menu == 2:
                        game_framework.quit()


def pause():
    pass

def resume():
    pass
