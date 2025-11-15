from pico2d import *
import game_framework
import play_mode
import select_character_mode
import title_mode

W, H = 1400, 900

background_1 = None
background_2 = None
background_3 = None
background_4 = None
background_5 = None

all_maps = ['colosseum', 'drum', 'marinpord', 'valley', 'village']  # 선택 가능한 맵 목록
num_maps = len(all_maps)

cursor_index = 0
map_locked = False

def right_down(e): return e[0] == 'INPUT' and e[1].type == SDL_KEYDOWN and e[1].key == SDLK_d
def left_down(e): return e[0] == 'INPUT' and e[1].type == SDL_KEYDOWN and e[1].key == SDLK_a
def lock_down(e): return e[0] == 'INPUT' and e[1].type == SDL_KEYDOWN and e[1].key == SDLK_j


# --- 리소스 로드/해제 ---
def open(char1, char2, maps):
    global background_1, background_2, background_3, background_4, background_5, cursor_index, map_locked
    global p1_char, p2_char

    p1_char = char1
    p2_char = char2

    background_1 = load_image('background_colosseum.png')
    background_2 = load_image('background_drum.png')
    background_3 = load_image('background_marinpord.png')
    background_4 = load_image('background_valley.png')
    background_5 = load_image('background_village.png')

    # 초기화
    cursor_index = 0
    map_locked = False

def init():
    pass

def finish():
    global background_1, background_2, background_3, background_4, background_5

    del background_1, background_2, background_3, background_4, background_5

def update():
    global map_locked

    # 맵 선택을 완료하면 다음 모드로 전환
    if map_locked:
        # 선택된 맵 이름을 가져옴
        maps = all_maps[cursor_index]
        # play_mode로 맵 정보를 인자로 전달
        delay(1)
        game_framework.change_mode(play_mode,p1_char, p2_char, maps)

def draw():
    clear_canvas()

    current_map_image = None
    if cursor_index == 0:
        current_map_image = background_1
    elif cursor_index == 1:
        current_map_image = background_2
    elif cursor_index == 2:
        current_map_image = background_3
    elif cursor_index == 3:
        current_map_image = background_4
    elif cursor_index == 4:
        current_map_image = background_5

    # 화면 상단 70% 정도를 맵 프리뷰 영역으로 사용
    if current_map_image:
        current_map_image.draw(W // 2, H * 0.55, W, H * 0.7)

    background_1.draw(100, 100, 100, 100)
    background_2.draw(200, 100, 100, 100)
    background_3.draw(300, 100, 100, 100)
    background_4.draw(400, 100, 100, 100)
    background_5.draw(500, 100, 100, 100)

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
            elif left_down(('INPUT', e)):
                cursor_index = (cursor_index - 1 + num_maps) % num_maps
            elif lock_down(('INPUT', e)):
                map_locked = True
                print(f"1P 선택 완료: {all_maps[cursor_index]}")
        # 모드 종료 (ESC 키 등)

def pause(): pass

def resume(): pass