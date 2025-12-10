from pico2d import *
import game_framework
import vs_mode
import select_character_mode

W, H = 1400, 900

background = None
background_1 = None
background_2 = None
background_3 = None
background_4 = None
background_5 = None
sky_1 = None
sky_2 = None
sky_3 = None
sky_4 = None
sky_5 = None
logo = None
icon_select = None
select_sfx = None

all_maps = ['colosseum', 'drum', 'marinpord', 'valley', 'village']  # 선택 가능한 맵 목록
num_maps = len(all_maps)

cursor_index = 0
map_locked = False
select = False

def right_down(e): return e[0] == 'INPUT' and e[1].type == SDL_KEYDOWN and e[1].key == SDLK_d
def left_down(e): return e[0] == 'INPUT' and e[1].type == SDL_KEYDOWN and e[1].key == SDLK_a
def lock_down(e): return e[0] == 'INPUT' and e[1].type == SDL_KEYDOWN and e[1].key == SDLK_j


# --- 리소스 로드/해제 ---
def open(char1, char2, maps):
    global background, background_1, background_2, background_3, background_4, background_5, cursor_index, map_locked
    global sky_1, sky_2, sky_3, sky_4, sky_5, icon_select
    global logo, p1_char, p2_char, select_sfx

    p1_char = char1
    p2_char = char2

    background = load_image("background_select.png")
    background_1 = load_image('background_colosseum.png')
    background_2 = load_image('background_drum.png')
    background_3 = load_image('background_marinpord.png')
    background_4 = load_image('background_valley.png')
    background_5 = load_image('background_village.png')
    sky_1 = load_image('sky_colosseum.png')
    sky_2 = load_image('sky_drum.png')
    sky_3 = load_image('sky_marinpord.png')
    sky_4 = load_image('sky_valley.png')
    sky_5 = load_image('sky_village.png')
    logo = load_image('logo_map.png')
    icon_select = load_image('icon_select.png')
    select_sfx = load_wav('click.wav')  # 메뉴 선택 "띡" 소리
    select_sfx.set_volume(90)

    # 초기화
    cursor_index = 0
    map_locked = False

def init():
    pass

def finish():
    global background, background_1, background_2, background_3, background_4, background_5, logo
    global sky_1, sky_2, sky_3, sky_4, sky_5, icon_select, select
    del background, background_1, background_2, background_3, background_4, background_5, logo
    del sky_1, sky_2, sky_3, sky_4, sky_5, icon_select

    select = False

def update():
    global map_locked

    # 맵 선택을 완료하면 다음 모드로 전환
    if map_locked and select:
        # 선택된 맵 이름을 가져옴
        maps = all_maps[cursor_index]
        # play_mode로 맵 정보를 인자로 전달
        delay(1)
        game_framework.change_mode(vs_mode,p1_char, p2_char, maps)

def draw():
    global select
    clear_canvas()

    background.draw(W // 2, H // 2)
    sky_1.draw(200, 100, 150, 100)
    sky_2.draw(450, 100, 150, 100)
    sky_3.draw(700, 100, 150, 100)
    sky_4.draw(950, 100, 150, 100)
    sky_5.draw(1200, 100, 150, 100)
    background_1.draw(200, 100, 150, 100)
    background_2.draw(450, 100, 150, 100)
    background_3.draw(700, 100, 150, 100)
    background_4.draw(950, 100, 150, 100)
    background_5.draw(1200, 100, 150, 100)

    current_map_image = None
    current_sky_image = None

    if cursor_index == 0:
        current_sky_image = sky_1
        sky_1.draw(200, 100, 200, 150)
        current_map_image = background_1
        background_1.draw(200, 100, 200, 150)
        logo.draw(200, 100, 350, 250)
    elif cursor_index == 1:
        current_sky_image = sky_2
        sky_2.draw(450, 100, 200, 150)
        current_map_image = background_2
        background_2.draw(450, 100, 200, 150)
        logo.draw(450, 100, 350, 250)
    elif cursor_index == 2:
        current_sky_image = sky_3
        sky_3.draw(700, 100, 200, 150)
        current_map_image = background_3
        background_3.draw(700, 100, 200, 150)
        logo.draw(700, 100, 350, 250)
    elif cursor_index == 3:
        current_sky_image = sky_4
        sky_4.draw(950, 100, 200, 150)
        current_map_image = background_4
        background_4.draw(950, 100, 200, 150)
        logo.draw(950, 100, 350, 250)
    elif cursor_index == 4:
        current_sky_image = sky_5
        sky_5.draw(1200, 100, 200, 150)
        current_map_image = background_5
        background_5.draw(1200, 100, 200, 150)
        logo.draw(1200, 100, 350, 250)

    # 화면 상단 70% 정도를 맵 프리뷰 영역으로 사용
    if current_map_image:
        current_sky_image.draw(W // 2, H * 0.6, W * 0.7, H * 0.7)
        current_map_image.draw(W // 2, H * 0.6, W * 0.7, H * 0.7)

    if map_locked:
        icon_select.draw(450, 800, 300, 300)
        select = True

    update_canvas()

def handle_events():
    global cursor_index, map_locked

    event_list = get_events()
    for e in event_list:
        if e.type == SDL_QUIT:
            game_framework.quit()
        elif e.type == SDL_KEYDOWN and e.key == SDLK_ESCAPE:
            game_framework.change_mode(select_character_mode)

        # --- map 입력 처리 (선택 완료되지 않았을 때만) ---
        if not map_locked:
            if right_down(('INPUT', e)):
                cursor_index = (cursor_index + 1) % num_maps
                select_sfx.play()
            elif left_down(('INPUT', e)):
                cursor_index = (cursor_index - 1 + num_maps) % num_maps
                select_sfx.play()
            elif lock_down(('INPUT', e)):
                map_locked = True
                print(f"1P 선택 완료: {all_maps[cursor_index]}")
                select_sfx.play()
        # 모드 종료 (ESC 키 등)

def pause(): pass

def resume(): pass