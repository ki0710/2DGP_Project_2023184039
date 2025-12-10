from pico2d import *

import common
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
from background import Sky_1, Sky_2, Sky_3, Sky_4, Sky_5, W, H
from ui import HPBar1, HPBar2, Supergauge1, Supergauge2

font = None
bell = None

game_over = False
winner = None
end_time = 0

start_phase = 0   # 0 = 1P 시작모션, 1 = 2P 시작모션, 2 = 조작 가능
start_motion_done_1p = False
start_motion_done_2p = False

# 카메라
camera_x = 0
camera_y = 0

# 줌
scale = 1.0
max_zoom_in = 2.2

# 슬로우 모션
slow_timer = 0
SLOW_DURATION = 0  # 슬로모션 유지 시간
SLOW_SCALE = 0   # 슬로모션 속도

round_time = 60   # 60초 제한
timer = round_time

round_number = 1
p1_round_win = 0
p2_round_win = 0
final_game_over = False
round_image = None
fight_time = 0
fight_start_time = None

tag_visible = False

def handle_events():
    global start_phase

    event_list = get_events()
    for event in event_list:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            game_framework.change_mode(title_mode)

        # 아직 조작 불가면 입력 무시
        if start_phase < 2:
            return

        if event.type == SDL_KEYDOWN or event.type == SDL_KEYUP:
                common.player1.handle_event(event)
                common.player2.handle_event(event)

def open(*args):
    global round_image, font, bell
    round_image = load_image("round_image.png")
    font = load_font('ENCR10B.TTF', 100)
    bell = load_wav('bell.wav')   # 메뉴 위/아래 이동 효과음
    bell.set_volume(64)

    map_name = args[2] if args and len(args) > 0 else "village"

    if map_name == "colosseum":
        common.sky = Sky_1()
        game_world.add_object(common.sky, 0)
        common.background = Background_1()
        game_world.add_object(common.background, 1)
        common.floor = Floor_1()
        game_world.add_object(common.floor, 2)
        game_world.add_collision_pair('player1:floor', None, common.floor)
        game_world.add_collision_pair('player2:floor', None, common.floor)

    elif map_name == "drum":
        common.sky = Sky_2()
        game_world.add_object(common.sky, 0)
        common.background = Background_2()
        game_world.add_object(common.background, 1)
        common.floor = Floor_2()
        game_world.add_object(common.floor, 2)
        game_world.add_collision_pair('player1:floor', None, common.floor)
        game_world.add_collision_pair('player2:floor', None, common.floor)

    elif map_name == "marinpord":
        common.sky = Sky_3()
        game_world.add_object(common.sky, 0)
        common.background = Background_3()
        game_world.add_object(common.background, 1)
        common.floor = Floor_3()
        game_world.add_object(common.floor, 2)
        game_world.add_collision_pair('player1:floor', None, common.floor)
        game_world.add_collision_pair('player2:floor', None, common.floor)

    elif map_name == "valley":
        common.sky = Sky_4()
        game_world.add_object(common.sky, 0)
        common.background = Background_4()
        game_world.add_object(common.background, 1)
        common.floor = Floor_4()
        game_world.add_object(common.floor, 2)
        game_world.add_collision_pair('player1:floor', None, common.floor)
        game_world.add_collision_pair('player2:floor', None, common.floor)

    elif map_name == "village":
        common.sky = Sky_5()
        game_world.add_object(common.sky, 0)
        common.background = Background_5()
        game_world.add_object(common.background, 1)
        common.floor = Floor_5()
        game_world.add_object(common.floor, 2)
        game_world.add_collision_pair('player1:floor', None, common.floor)
        game_world.add_collision_pair('player2:floor', None, common.floor)

    p1_char_name = args[0] if args and len(args) > 0 else "luffy"
    p2_char_name = args[1] if args and len(args) > 1 else "naruto"

    if p1_char_name == "luffy":
        common.player1 = Luffy(index=1)
        common.player1.face_dir = 1  # 오른쪽 (right)
        game_world.add_object(common.player1, 2)
        game_world.add_collision_pair('player1:player2', common.player1, None)
        game_world.add_collision_pair('player1:floor', common.player1, None)

    elif p1_char_name == "zoro":
        common.player1 = Zoro(index=1)
        common.player1.face_dir = 1  # 오른쪽 (right)
        game_world.add_object(common.player1, 2)
        game_world.add_collision_pair('player1:player2', common.player1, None)
        game_world.add_collision_pair('player1:floor', common.player1, None)

    elif p1_char_name == "sanji":
        common.player1 = Sanji(index=1)
        common.player1.face_dir = 1  # 오른쪽 (right)
        game_world.add_object(common.player1, 2)
        game_world.add_collision_pair('player1:player2', common.player1, None)
        game_world.add_collision_pair('player1:floor', common.player1, None)

    elif p1_char_name == "usopp":
        common.player1 = Usopp(index=1)
        common.player1.face_dir = 1  # 오른쪽 (right)
        game_world.add_object(common.player1, 2)
        game_world.add_collision_pair('player1:player2', common.player1, None)
        game_world.add_collision_pair('player1:floor', common.player1, None)

    elif p1_char_name == "naruto":
        common.player1 = Naruto(index=1)
        common.player1.face_dir = 1  # 오른쪽 (right)
        game_world.add_object(common.player1, 2)
        game_world.add_collision_pair('player1:player2', common.player1, None)
        game_world.add_collision_pair('player1:floor', common.player1, None)

    elif p1_char_name == "naruto2":
        common.player1 = Naruto2(index=1)
        common.player1.face_dir = 1  # 오른쪽 (right)
        game_world.add_object(common.player1, 2)
        game_world.add_collision_pair('player1:player2', common.player1, None)
        game_world.add_collision_pair('player1:floor', common.player1, None)

    elif p1_char_name == "kakasi":
        common.player1 = Kakasi(index=1)
        common.player1.face_dir = 1  # 오른쪽 (right)
        game_world.add_object(common.player1, 2)
        game_world.add_collision_pair('player1:player2', common.player1, None)
        game_world.add_collision_pair('player1:floor', common.player1, None)

    elif p1_char_name == "gaara":
        common.player1 = Gaara(index=1)
        common.player1.face_dir = 1  # 오른쪽 (right)
        game_world.add_object(common.player1, 2)
        game_world.add_collision_pair('player1:player2', common.player1, None)
        game_world.add_collision_pair('player1:floor', common.player1, None)

    if p2_char_name == "luffy":
        common.player2 = Luffy(index=2)
        common.player2.face_dir = -1  # 왼쪽 (left)
        game_world.add_object(common.player2, 2)
        game_world.add_collision_pair('player1:player2', None, common.player2)
        game_world.add_collision_pair('player2:floor', common.player2, None)

    elif p2_char_name == "zoro":
        common.player2 = Zoro(index=2)
        common.player2.face_dir = -1  # 왼쪽 (left)
        game_world.add_object(common.player2, 2)
        game_world.add_collision_pair('player1:player2', None, common.player2)
        game_world.add_collision_pair('player2:floor', common.player2, None)

    elif p2_char_name == "sanji":
        common.player2 = Sanji(index=2)
        common.player2.face_dir = -1  # 왼쪽 (left)
        game_world.add_object(common.player2, 2)
        game_world.add_collision_pair('player1:player2', None, common.player2)
        game_world.add_collision_pair('player2:floor', common.player2, None)

    elif p2_char_name == "usopp":
        common.player2 = Usopp(index=2)
        common.player2.face_dir = -1  # 왼쪽 (left)
        game_world.add_object(common.player2, 2)
        game_world.add_collision_pair('player1:player2', None, common.player2)
        game_world.add_collision_pair('player2:floor', common.player2, None)

    elif p2_char_name == "naruto":
        common.player2 = Naruto(index=2)
        common.player2.face_dir = -1  # 왼쪽 (left)
        game_world.add_object(common.player2, 2)
        game_world.add_collision_pair('player1:player2', None, common.player2)
        game_world.add_collision_pair('player2:floor', common.player2, None)

    elif p2_char_name == "naruto2":
        common.player2 = Naruto2(index=2)
        common.player2.face_dir = -1  # 왼쪽 (left)
        game_world.add_object(common.player2, 2)
        game_world.add_collision_pair('player1:player2', None, common.player2)
        game_world.add_collision_pair('player2:floor', common.player2, None)

    elif p2_char_name == "kakasi":
        common.player2 = Kakasi(index=2)
        common.player2.face_dir = -1  # 왼쪽 (left)
        game_world.add_object(common.player2, 2)
        game_world.add_collision_pair('player1:player2', None, common.player2)
        game_world.add_collision_pair('player2:floor', common.player2, None)

    elif p2_char_name == "gaara":
        common.player2 = Gaara(index=2)
        common.player2.face_dir = -1  # 왼쪽 (left)
        game_world.add_object(common.player2, 2)
        game_world.add_collision_pair('player1:player2', None, common.player2)
        game_world.add_collision_pair('player2:floor', common.player2, None)

    common.hp1 = HPBar1(common.player1, 300, 780)
    common.hp2 = HPBar2(common.player2, 1100, 780)
    game_world.add_object(common.hp1, 4)
    game_world.add_object(common.hp2, 4)

    common.sg1 = Supergauge1(common.player1, 300, 735)
    common.sg2 = Supergauge2(common.player2, 1100, 735)
    game_world.add_object(common.sg1, 4)
    game_world.add_object(common.sg2, 4)

    global number_images
    number_images = [load_image(f"number_{i}.png") for i in range(10)]

    global start_phase
    start_phase = 0
    common.player1.state_machine.change_state(common.player1.Startpose)

    global tag1_img, tag2_img
    tag1_img = load_image("logo_1p.png")
    tag2_img = load_image("logo_2p.png")

    global game_over, winner, end_time, camera_x, camera_y, scale, timer, final_game_over
    global round_number, p1_round_win, p2_round_win, slow_timer

    # 게임 상태 리셋
    game_over = False
    final_game_over = False
    winner = None
    end_time = 0
    camera_x = 0
    camera_y = 0
    scale = 1.0
    common.player1.start_pose_finished = False
    common.player2.start_pose_finished = False
    timer = round_time
    round_number = 1              # 새 게임이니까 1라운드부터
    p1_round_win = 0
    p2_round_win = 0

    slow_timer = 0
    game_framework.time_scale = 1.0  # 혹시 슬로우모션 켜진 채로 남았을 수도 있으니 안전하게

def init(*args):
    game_world.add_collision_pair('player1:player2', common.player1, common.player2)
    game_world.add_collision_pair('player1:floor', common.player1, common.floor)
    game_world.add_collision_pair('player2:floor', common.player2, common.floor)
    pass

def finish():
    game_world.clear()

def update():
    global start_phase, game_over, end_time, slow_timer, timer, winner, font

    # 슬로모션 타이머
    if slow_timer > 0:
        slow_timer -= game_framework.frame_time
        if slow_timer <= 0:
            slow_timer = 0
            game_framework.time_scale = 1.0  # 정상 속도 복귀

    # 1P 시작 모션
    if start_phase == 0:
        game_world.update()
        update_camera_zoom()

        # 1P 모션 끝났는지 체크
        if common.player1.start_pose_finished:
            start_phase = 1
            common.player2.state_machine.change_state(common.player2.Startpose)
        return

    # 2P 시작 모션
    if start_phase == 1:
        game_world.update()
        update_camera_zoom()

        if common.player2.start_pose_finished:
            start_phase = 2   # 이제 둘 다 끝남 → 게임 시작
        return

    global tag_visible
    dx = abs(common.player1.x - common.player2.x)

    # 500px 이상 떨어지면 tag 표시, 아니면 숨김
    if dx >= 400:
        tag_visible = True
    else:
        tag_visible = False

    if final_game_over:
        game_world.update()

        # 5초 뒤 타이틀로 이동
        if get_time() - end_time >= 1:
            import title_mode
            game_framework.change_mode(title_mode)
        return

    if game_over and not final_game_over:
        # 승리 포즈 등 애니메이션은 계속 돌림
        game_world.update()

        # KO / 타임오버 후 3초 정도 보여주고 다음 라운드 처리
        if get_time() - end_time >= 3:
            finish_round()
        return

    # 타이머
    if start_phase == 2 and not game_over:
        timer -= game_framework.frame_time  # 초당 감소
        if timer <= 0:
            timer = 0

            # 체력 비교
            p1 = common.player1
            p2 = common.player2

            if p1.hp > p2.hp:
                winner = 1
                p1.state_machine.change_state(p1.Winpose)
            elif p2.hp > p1.hp:
                winner = 2
                p2.state_machine.change_state(p2.Winpose)
            else:
                winner = 0

            game_over = True
            end_time = get_time()

    # 정상 게임 진행
    game_world.update()
    game_world.handle_collisions()
    update_camera_zoom()

def draw():
    global font, fight_time
    clear_canvas()
    game_world.render()

    # ==== Timer UI ====
    display_time = int(timer)

    if display_time < 10:
        alert = (timer <= 10) and (int(get_time() * 4) % 2 == 0)
        if not alert:
            draw_number(display_time, W // 2, 780)
    else:
        draw_number(display_time, W // 2 - 40, 780)

    if start_phase < 2:
        font.draw(W // 2 - 200, H // 2, f"ROUND {round_number}", (255, 0, 0))
    elif start_phase == 2:
        if fight_start_time is not None and get_time() - fight_start_time < 1.0:
            font.draw(W // 2 - 150, H // 2, "FIGHT!!", (255, 0, 0))
            bell.play()

    if tag_visible:
        # 카메라 값 반영
        cx = camera_x
        cy = camera_y
        s = scale

        # P1 표시 위치
        x1 = (common.player1.x - cx) * s
        y1 = ((common.player1.y + 120) - cy) * s
        tag1_img.draw(x1, y1, 130, 130)

        # P2 표시 위치
        x2 = (common.player2.x - cx) * s
        y2 = ((common.player2.y + 120) - cy) * s
        tag2_img.draw(x2, y2, 150, 150)

    if p1_round_win == 1:
        round_image.draw(250, 700, 60, 50)

    if p2_round_win == 1:
        round_image.draw(1150, 700, 60, 50)

    if game_over:
        draw_winner_text()

    update_canvas()


def pause():
    pass

def resume():
    pass


def draw_winner_text():
    font = load_font('ENCR10B.TTF', 100)
    if winner == 1:
        font.draw(W // 2 - 300, H // 2, "PLAYER 1 WIN", (255, 0, 0))
    elif winner == 2:
        font.draw(W // 2 - 300, H // 2, "PLAYER 2 WIN", (255, 0, 0))
    else:
        font.draw(W // 2 - 300, H // 2, "Draw", (255, 0, 0))


def notify_start_pose_done(index):
    global start_phase, fight_start_time

    # 1P 모션 끝 → 2P 모션 시작1
    if index == 1 and start_phase == 0:
        start_phase = 1
        common.player2.state_machine.change_state(common.player2.Startpose)
        return

    # 2P 모션 끝 → 게임 조작 가능
    if index == 2 and start_phase == 1:
        start_phase = 2
        # 둘을 Idle로 전환
        common.player1.state_machine.change_state(common.player1.IDLE)
        common.player2.state_machine.change_state(common.player2.IDLE)
        fight_start_time = get_time()
        return

def update_camera_zoom():
    global camera_x, camera_y, scale, max_zoom_in

    p1 = common.player1
    p2 = common.player2

    # 실제 월드 중심 계산
    if start_phase == 0:
        # 1P 연출
        center_x = p1.x
        center_y = 0

    elif start_phase == 1:
        # 2P 연출
        center_x = p2.x
        center_y = 0

    else:
        # 두 캐릭터 중간점
        center_x = (p1.x + p2.x) / 2
        center_y = (p1.y + p2.y) / 2

    # 타겟 카메라
    # 1) 카메라 위치 계산
    desired_camera_x = center_x - (W / (2 * scale))
    desired_camera_y = (center_y - (H / (2 * scale))) * 2

    # 2) 배경 범위 읽기
    bg_w = common.background.image.w
    bg_h = common.background.image.h

    # 3) 카메라 범위 제한 (Zoom 고려)
    max_camera_x = (bg_w) - ((W - 1) / scale)
    max_camera_y = (bg_h) - ((H - 1) / scale)

    # 4) Clamp
    desired_camera_x = (max(0, min(desired_camera_x, max_camera_x)))
    desired_camera_y = (max(0, min(desired_camera_y, max_camera_y)))

    # 5) 부드럽게 따라가기
    camera_x += (desired_camera_x - camera_x) * 0.15
    camera_y += (desired_camera_y - camera_y) * 0.15

    # ---------------- ZOOM 계산 ----------------
    # 두 캐릭터 사이 거리
    distance_x = abs(p1.x - p2.x)
    distance_y = abs(p1.y - p2.y)

    # 거리 기준값 (x 기준)
    distance_max = 1200  # 멀리 떨어졌을 때 거리
    distance_min = 150  # 매우 가까운 거리

    # 0~1 로 정규화 (x 거리만으로 기본 줌 계산)
    t = (distance_x - distance_min) / (distance_max - distance_min)
    t = max(0.0, min(1.0, t))  # clamp

    fixed_scale = 2

    # 1) 기본 줌 계산 (예전 로직 그대로)
    if distance_x < 320:
        base_target_scale = fixed_scale
    else:
        base_target_scale = max_zoom_in - (max_zoom_in - 1.0) * t  # 1.0 ~ max_zoom_in 사이

    # 2) 점프에 의한 추가 줌아웃 보정
    max_y_gap = 300.0
    y_t = min(1.0, distance_y / max_y_gap)  # 0 ~ 1

    if distance_x < 0:
        max_extra_zoom_out = 0.6
    elif distance_x < 25:
        max_extra_zoom_out = 0.5
    elif distance_x < 50:
        max_extra_zoom_out = 0.4
    elif distance_x < 75:
        max_extra_zoom_out = 0.3
    elif distance_x < 100:
        max_extra_zoom_out = 0.2
    elif distance_x < 125:
        max_extra_zoom_out = 0.1
    else:
        max_extra_zoom_out = 0.0

    extra_zoom_out = max_extra_zoom_out * y_t

    # 줌아웃 효과
    target_scale = base_target_scale - extra_zoom_out

    # 1.0 아래로 내려가지 않게 막기
    if target_scale < 1.0:
        target_scale = 1.0

    # 3) 부드럽게 보간
    scale += (target_scale - scale) * 0.12

# 슬로우모션 함수
def start_slow_motion(duration=SLOW_DURATION, scale=SLOW_SCALE):
    global slow_timer
    slow_timer = duration
    game_framework.time_scale = scale

def draw_number(num, x, y, digit_width=100, digit_height=150, spacing=-40):
    num_str = str(num)

    cx = x
    for ch in num_str:
        digit = int(ch)
        img = number_images[digit]
        img.draw(cx, y, digit_width, digit_height)
        cx += digit_width + spacing

def finish_round():
    global round_number, p1_round_win, p2_round_win, game_over, timer, final_game_over, end_time

    # 승 라운드 기록
    if winner == 1:
        p1_round_win += 1
    elif winner == 2:
        p2_round_win += 1

    # 2라운드 승리한 플레이어가 있으면 최종 게임 종료
    if p1_round_win == 2 or p2_round_win == 2:
        final_game_over = True
        game_over = False       # 라운드는 끝났고, 이제는 최종 종료 상태
        end_time = get_time()   # 여기 시점부터 5초 후 타이틀 이동
    else:
        round_number += 1
        reset_round()


def reset_round():
    global timer, start_phase, game_over

    print("RESET ROUND", round_number)

    game_over = False  # 새 라운드 시작이므로 라운드 종료 상태 해제

    # 위치/HP 리셋
    common.player1.hp = 100
    common.player2.hp = 100

    common.player1.super_gauge = 0
    common.player2.super_gauge = 0

    common.player1.x, common.player1.y = 400, 90
    common.player2.x, common.player2.y = 1000, 90

    # ★ Startpose 애니메이션을 다시 시작하기 위한 초기화
    common.player1.start_pose_finished = False
    common.player2.start_pose_finished = False
    common.player1.frame = 0
    common.player2.frame = 0

    # ★ Startpose로 상태 전환 (Idle 쓰면 절대 안됨)
    common.player1.state_machine.change_state(common.player1.Startpose)

    # round timer 초기화
    timer = round_time

    # 둘 다 Startpose부터 다시
    start_phase = 0
