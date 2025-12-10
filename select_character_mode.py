from pico2d import *
import game_framework
import select_map_mode
import title_mode

W, H = 1400, 900

background = None

icon_luffy = None
icon_zoro = None
icon_sanji = None
icon_usopp = None
icon_naruto = None
icon_naruto2 = None
icon_kakasi = None
icon_gaara = None

luffy_choice = None
zoro_choice = None
sanji_choice = None
usopp_choice = None
naruto_choice = None
naruto2_choice = None
kakasi_choice = None
gaara_choice = None

icon_1p = None
icon_2p = None
select_sfx = None

icon_select = None

all_characters = ['luffy', 'zoro', 'sanji', 'usopp', 'naruto', 'naruto2', 'kakasi', 'gaara']  # 선택 가능한 캐릭터 목록
num_characters = len(all_characters)

p1_cursor_index = 0
p2_cursor_index = 4

p1_locked = False
p2_locked = False
select = False

def p1_right_down(e):
    # 1P는 'D' 키를 사용한다고 가정
    return e[0] == 'INPUT' and e[1].type == SDL_KEYDOWN and e[1].key == SDLK_d
def p1_left_down(e):
    # 1P는 'A' 키를 사용한다고 가정
    return e[0] == 'INPUT' and e[1].type == SDL_KEYDOWN and e[1].key == SDLK_a
def p1_lock_down(e):
    # 1P는 'SPACE' 키를 사용한다고 가정
    return e[0] == 'INPUT' and e[1].type == SDL_KEYDOWN and e[1].key == SDLK_j
def p2_right_down(e):
    # 2P는 'RIGHT' 키를 사용한다고 가정
    return e[0] == 'INPUT' and e[1].type == SDL_KEYDOWN and e[1].key == SDLK_RIGHT
def p2_left_down(e):
    # 2P는 'LEFT' 키를 사용한다고 가정
    return e[0] == 'INPUT' and e[1].type == SDL_KEYDOWN and e[1].key == SDLK_LEFT
def p2_lock_down(e):
    # 2P는 'RETURN' (Enter) 키를 사용한다고 가정
    return e[0] == 'INPUT' and e[1].type == SDL_KEYDOWN and e[1].key == SDLK_KP_1

# --- 리소스 로드/해제 ---
def  open (*args):
    global background, icon_luffy, icon_zoro, icon_sanji, icon_usopp, icon_naruto, icon_naruto2, icon_kakasi, icon_gaara, icon_1p, icon_2p
    global luffy_choice, zoro_choice, sanji_choice, usopp_choice, naruto_choice, naruto2_choice, kakasi_choice, gaara_choice
    global p1_cursor_index, p2_cursor_index, p1_locked, p2_locked, select, icon_select, select_sfx

    background = load_image('background_select.png')
    icon_luffy = load_image('luffy_icon.png')
    icon_zoro = load_image('zoro_icon.png')
    icon_sanji = load_image('sanji_icon.png')
    icon_usopp = load_image('usopp_icon.png')
    icon_naruto = load_image('naruto_icon.png')
    icon_naruto2 = load_image('naruto2_icon.png')
    icon_kakasi = load_image('kakasi_icon.png')
    icon_gaara = load_image('gaara_icon.png')
    icon_1p = load_image('icon_1p.png')
    icon_2p = load_image('icon_2p.png')
    luffy_choice = load_image('luffy_choice.png')
    zoro_choice = load_image('zoro_choice.png')
    sanji_choice = load_image('sanji_choice.png')
    usopp_choice = load_image('usopp_choice.png')
    naruto_choice = load_image('naruto_choice.png')
    naruto2_choice = load_image('naruto2_choice.png')
    kakasi_choice = load_image('kakasi_choice.png')
    gaara_choice = load_image('gaara_choice.png')
    icon_select = load_image('icon_select.png')
    select_sfx = load_wav('click.wav')  # 메뉴 선택 "띡" 소리
    select_sfx.set_volume(90)

    # 초기화
    p1_cursor_index = 0
    p2_cursor_index = 4
    p1_locked = False
    p2_locked = False
    select = False


def init():
    pass

def finish():
    global background, icon_luffy, icon_zoro, icon_sanji, icon_usopp, icon_naruto, icon_naruto2, icon_kakasi, icon_gaara, icon_1p, icon_2p
    global luffy_choice, zoro_choice, sanji_choice, usopp_choice, naruto_choice, naruto2_choice, kakasi_choice, gaara_choice
    global icon_select

    del background, icon_luffy, icon_zoro, icon_sanji, icon_usopp, icon_naruto, icon_naruto2, icon_kakasi, icon_gaara, icon_1p, icon_2p
    del luffy_choice, zoro_choice, sanji_choice, usopp_choice, naruto_choice, naruto2_choice, kakasi_choice, gaara_choice
    del icon_select


def update():
    global p1_locked, p2_locked, select

    # 1P와 2P 모두 선택을 완료하면 다음 모드로 전환
    if p1_locked and p2_locked and select:
        # 선택된 캐릭터 이름을 가져옴
        p1_char = all_characters[p1_cursor_index]
        p2_char = all_characters[p2_cursor_index]
        # play_mode로 두 캐릭터 정보를 인자로 전달
        delay(1)
        game_framework.change_mode(select_map_mode, p1_char, p2_char, None)

def draw():
    global select
    clear_canvas()

    background.draw(W // 2, H // 2, W, H)

    if p1_cursor_index == 0:
        luffy_choice.composite_draw(0, 'h', 250, 400, 1000, 800)
    elif p1_cursor_index == 1:
        zoro_choice.draw(350, 400, 800, 800)
    elif p1_cursor_index == 2:
        sanji_choice.composite_draw(0,'h',300, 400, 450, 770)
    elif p1_cursor_index == 3:
        usopp_choice.draw(300, 500, 500, 550)
    elif p1_cursor_index == 4:
        naruto_choice.draw(300, 400, 700, 750)
    elif p1_cursor_index == 5:
        naruto2_choice.composite_draw(0, 'h', 300, 500, 550, 700)
    elif p1_cursor_index == 6:
        kakasi_choice.composite_draw(0, 'h', 250, 400, 350, 700)
    elif p1_cursor_index == 7:
        gaara_choice.composite_draw(0, 'h', 300, 400, 450, 700)

    if p2_cursor_index == 0:
        luffy_choice.draw(1150, 400, 1000, 800)
    elif p2_cursor_index == 1:
        zoro_choice.composite_draw(0, 'h', 1050, 400, 800, 800)
    elif p2_cursor_index == 2:
        sanji_choice.draw(1100, 400, 450, 770)
    elif p2_cursor_index == 3:
        usopp_choice.composite_draw(0, 'h', 1100, 500, 500, 550)
    elif p2_cursor_index == 4:
        naruto_choice.composite_draw(0, 'h',1100, 400, 700, 750)
    elif p2_cursor_index == 5:
        naruto2_choice.draw(1100, 500, 550, 700)
    elif p2_cursor_index == 6:
        kakasi_choice.draw(1150, 400, 350, 700)
    elif p2_cursor_index == 7:
        gaara_choice.draw(1100, 400, 450, 700)

    icon_luffy.draw(100, 150, 120, 150)
    icon_zoro.draw(250, 150, 120, 150)
    icon_sanji.draw(400, 150, 120, 150)
    icon_usopp.draw(550, 150, 120, 150)
    icon_naruto.draw(850, 150, 120, 150)
    icon_naruto2.draw(1000, 150, 120, 150)
    icon_kakasi.draw(1150, 150, 120, 150)
    icon_gaara.draw(1300, 150, 120, 150)

    if p1_cursor_index == 0:
        icon_1p.draw(100, 150, 220, 250)
    elif p1_cursor_index == 1:
        icon_1p.draw(250, 150, 220, 250)
    elif p1_cursor_index == 2:
        icon_1p.draw(400, 150, 220, 250)
    elif p1_cursor_index == 3:
        icon_1p.draw(550, 150, 220, 250)
    elif p1_cursor_index == 4:
        icon_1p.draw(850, 150, 220, 250)
    elif p1_cursor_index == 5:
        icon_1p.draw(1000, 150, 220, 250)
    elif p1_cursor_index == 6:
        icon_1p.draw(1150, 150, 220, 250)
    elif p1_cursor_index == 7:
        icon_1p.draw(1300, 150, 220, 250)

    if p2_cursor_index == 0:
        icon_2p.draw(100, 150, 220, 250)
    elif p2_cursor_index == 1:
        icon_2p.draw(250, 150, 220, 250)
    elif p2_cursor_index == 2:
        icon_2p.draw(400, 150, 220, 250)
    elif p2_cursor_index == 3:
        icon_2p.draw(550, 150, 220, 250)
    elif p2_cursor_index == 4:
        icon_2p.draw(850, 150, 220, 250)
    elif p2_cursor_index == 5:
        icon_2p.draw(1000, 150, 220, 250)
    elif p2_cursor_index == 6:
        icon_2p.draw(1150, 150, 220, 250)
    elif p2_cursor_index == 7:
        icon_2p.draw(1300, 150, 220, 250)

    if p1_locked:
        icon_select.draw(300, 800, 300, 300)
        if p2_locked:
            select = True
    if p2_locked:
        icon_select.draw(1100, 800, 300, 300)
        if p1_locked:
            select = True

    update_canvas()

def handle_events():
    global p1_cursor_index, p2_cursor_index, p1_locked, p2_locked

    event_list = get_events()
    for e in event_list:
        if e.type == SDL_QUIT:
            game_framework.quit()
        elif e.type == SDL_KEYDOWN and e.key == SDLK_ESCAPE:
            game_framework.change_mode(title_mode)

        # --- 1P 입력 처리 (선택 완료되지 않았을 때만) ---
        if not p1_locked:
            if p1_right_down(('INPUT', e)):
                p1_cursor_index = (p1_cursor_index + 1) % num_characters
                select_sfx.play()
            elif p1_left_down(('INPUT', e)):
                p1_cursor_index = (p1_cursor_index - 1 + num_characters) % num_characters
                select_sfx.play()
            elif p1_lock_down(('INPUT', e)):
                p1_locked = True
                print(f"1P 선택 완료: {all_characters[p1_cursor_index]}")
                select_sfx.play()

        # --- 2P 입력 처리 (선택 완료되지 않았을 때만) ---
        if not p2_locked:
            if p2_right_down(('INPUT', e)):
                p2_cursor_index = (p2_cursor_index + 1) % num_characters
                select_sfx.play()
            elif p2_left_down(('INPUT', e)):
                p2_cursor_index = (p2_cursor_index - 1 + num_characters) % num_characters
                select_sfx.play()
            elif p2_lock_down(('INPUT', e)):
                p2_locked = True
                print(f"2P 선택 완료: {all_characters[p2_cursor_index]}")
                select_sfx.play()
        # 모드 종료 (ESC 키 등)

def pause(): pass

def resume(): pass