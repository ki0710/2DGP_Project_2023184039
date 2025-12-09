from pico2d import *
from sdl2 import *
import game_framework
import play_mode
from state_machine import StateMachine
from throw import Shuriken
import game_world

# =========================================================
# naruto 클래스
# =========================================================
class Naruto:
    def __init__(self, index):
        if index == 1:
            self.x, self.y = 400, 90
        else:
            self.x, self.y = 1000, 90
        self.frame = 0
        self.face_dir = 1
        self.dir = 0
        self.index = index
        self.is_grounded = True
        self.name = 'naruto'
        self.image = load_image('naruto_sprite.png')

        # 피격
        self.hp = 100  # 체력
        self.is_guarding = False
        self.hit_once = False
        self.knockback_x = 0
        self.knockback_y = 0
        self.is_knockback = False
        self.super_gauge = 0  # 현재 필살기 게이지
        self.super_max = 100  # 가득 차야 발동 가능
        self.skip_guard_enter = False

        # Pushbox
        self.pushbox = (-20, -40, 40, 80)

        # Hurtbox / Hitbox
        self.default_hurtbox = (-15, -40, 30, 80)  # 몸통 피격 판정
        self.hurtboxes = []  # 매 프레임 갱신
        self.hitboxes = []   # 공격 프레임에만 생성

        # 눌린 키 상태
        self.pressed_keys = set()

        # 점프 관련 변수
        self.jump_velocity = 0.0
        self.jump_speed = 800
        self.gravity = 2000
        self.jump_count = 2
        self.is_jumping = False
        self.base_y = 90
        self.jump_attack_used = False  # 점프중 공격 한번

        # 대시 관련 변수
        self.dash_start_time = 0
        self.dash_duration = 0.20  # 대시 유지
        self.dash_speed = 1000  # 대시 속도
        self.last_dash_time = -999  # 마지막 대시 사용 시각
        self.dash_cooldown = 0.6  # 쿨타임

        self.start_pose_finished = False

        # 상태 객체 생성
        self.Startpose = Startpose(self)
        self.IDLE = Idle(self)
        self.Run = Run(self)
        self.Guard = Guard(self)
        self.GuardHit = GuardHit(self)
        self.Jump = Jump(self)
        self.Dash = Dash(self)
        self.Attack = Attack(self)
        self.Upattack = Upattack(self)
        self.Downattack = Downattack(self)
        self.Attack2 = Attack2(self)
        self.Attack3 = Attack3(self)
        self.SpecialAttack = SpecialAttack(self)
        self.JumpAttack = JumpAttack(self)
        self.JumpDownAttack = JumpDownAttack(self)
        self.Hit = Hit(self)
        self.Knockdown = Knockdown(self)
        self.Standup = Standup(self)
        self.Winpose = Winpose(self)

        # 상태 머신 초기화
        self.state_machine = StateMachine(self.IDLE, {
            self.Startpose: {},
            self.IDLE: {},
            self.Run: {},
            self.Guard: {},
            self.GuardHit: {},
            self.Jump: {},
            self.Dash: {},
            self.Attack: {},
            self.Upattack: {},
            self.Downattack: {},
            self.Attack2: {},
            self.Attack3: {},
            self.SpecialAttack: {},
            self.JumpAttack: {},
            self.JumpDownAttack: {},
            self.Hit: {},
            self.Knockdown: {},
            self.Standup: {},
            self.Winpose: {},
        })

    # ----------------------------------------------------
    # 입력 처리 / 상태 전이
    # ----------------------------------------------------
    def _update_state(self):
        # 입력 감지
        if self.index == 1:
            up = SDLK_w in self.pressed_keys
            left = SDLK_a in self.pressed_keys
            right = SDLK_d in self.pressed_keys
            guard = SDLK_s in self.pressed_keys
            jump = SDLK_k in self.pressed_keys
            dash = SDLK_l in self.pressed_keys
            attack = SDLK_j in self.pressed_keys
            attack2 = SDLK_u in self.pressed_keys
            attack3 = SDLK_i in self.pressed_keys
            special_attack = SDLK_o in self.pressed_keys
        else:
            up = SDLK_UP in self.pressed_keys
            left = SDLK_LEFT in self.pressed_keys
            right = SDLK_RIGHT in self.pressed_keys
            guard = SDLK_DOWN in self.pressed_keys
            jump = SDLK_KP_2 in self.pressed_keys
            dash = SDLK_KP_3 in self.pressed_keys
            attack = SDLK_KP_1 in self.pressed_keys
            attack2 = SDLK_KP_4 in self.pressed_keys
            attack3 = SDLK_KP_5 in self.pressed_keys
            special_attack = SDLK_KP_6 in self.pressed_keys

        # 시작 모션 중에는 입력 무시
        if play_mode.start_phase < 2:
            return

        # 공격 중에는 상태 변경 금지
        if isinstance(self.state_machine.cur_state, Attack) or \
                isinstance(self.state_machine.cur_state, Upattack) or \
                isinstance(self.state_machine.cur_state, Downattack) or \
                isinstance(self.state_machine.cur_state, Attack2) or \
                isinstance(self.state_machine.cur_state, Attack3) or \
                isinstance(self.state_machine.cur_state, SpecialAttack) or \
                isinstance(self.state_machine.cur_state, JumpAttack) or \
                isinstance(self.state_machine.cur_state, JumpDownAttack):
            return
        # Dash 중이면 다른 입력 무시
        if isinstance(self.state_machine.cur_state, Dash):
            return
        # 다운/기상 중 입력 무시
        if isinstance(self.state_machine.cur_state, (Knockdown, Standup, Winpose)):
            return

        # Hit / Knockdown / Winpose 상태에서는 방향 변경 금지
        if isinstance(self.state_machine.cur_state, (Hit, Knockdown, Winpose, GuardHit)):
            return

        # 시작 모션 중에는 어떤 입력도 무시
        if isinstance(self.state_machine.cur_state, Startpose):
            return

        # 점프 중 상태
        if self.is_jumping:
            # 더블 점프
            if jump and self.jump_count > 0:
                if self.do_double_jump():
                    return

            # 점프 중 아래 + 공격 (JumpDownAttack)
            if guard and attack:
                self.state_machine.change_state(self.JumpDownAttack)
                return

            # 점프 중 기본 공격 (JumpAttack)
            if attack:
                if self.jump_attack_used:
                    return
                self.jump_attack_used = True
                self.state_machine.change_state(self.JumpAttack)
                return

            if special_attack:
                if self.super_gauge >= self.super_max:
                    self.state_machine.change_state(self.SpecialAttack)
                    self.super_gauge = 0  # 사용 후 게이지 초기화
                else:
                    pass
                return

            # 점프 중 이동 처리
            self.dir = 0
            if left and not right:
                self.dir = self.face_dir = -1
            elif right and not left:
                self.dir = self.face_dir = 1
            return  # 점프 중이면 지상 상태 로직은 무시

        # 지상에서 점프 시작
        if not guard and jump and self.jump_count > 0:
            self.jump_attack_used = False
            self.state_machine.change_state(self.Jump)
            return

        # 대시 입력
        if not guard:
            if dash:
                now = get_time()
                if now - self.last_dash_time >= self.dash_cooldown:
                    self.state_machine.change_state(self.Dash)
                    return

        # 공격 입력 (지상)
        if up and attack:
            self.state_machine.change_state(self.Upattack)
            return

        if guard:
            if attack:
                self.state_machine.change_state(self.Downattack)
                return

        else: # not guard
            if attack:
                self.state_machine.change_state(self.Attack)
                return
            elif attack2:
                self.state_machine.change_state(self.Attack2)
                return
            elif attack3:
                self.state_machine.change_state(self.Attack3)
                return
            elif special_attack:
                if self.super_gauge >= self.super_max:
                    self.state_machine.change_state(self.SpecialAttack)
                    self.super_gauge = 0  # 사용 후 게이지 초기화
                else:
                    print("필살기 게이지 부족!")  # 디버그 출력
                return

        # 나머지 이동/가드 처리 (지상)
        if left and right:
            if guard:
                self.state_machine.change_state(self.Guard)
                self.dir = 0
            else:
                self.state_machine.change_state(self.IDLE)
                self.dir = 0

        elif left:
            if guard:
                self.state_machine.change_state(self.Guard)
                self.dir = 0
            else:
                self.state_machine.change_state(self.Run)
                self.dir = self.face_dir = -1

        elif right:
            if guard:
                self.state_machine.change_state(self.Guard)
                self.dir = 0
            else:
                self.state_machine.change_state(self.Run)
                self.dir = self.face_dir = 1
        else:
            if guard:
                self.state_machine.change_state(self.Guard)
                self.dir = 0
            else:
                self.state_machine.change_state(self.IDLE)
                self.dir = 0

    # ----------------------------------------------------
    # 메인 업데이트
    # ----------------------------------------------------
    def update(self):
        # 가드 피격 중
        if self.state_machine.cur_state == self.GuardHit:
            self.state_machine.update()
            return

        # 매 프레임 기본 hurtbox 설정
        self.hurtboxes = [self.default_hurtbox]
        # hitbox는 기본적으로 비워두고, 공격 상태에서만 채움
        self.hitboxes = []

        # 넉백 처리
        if self.is_knockback:
            dt = game_framework.frame_time
            self.x += self.knockback_x * dt
            self.y += self.knockback_y * dt

            # 중력 적용
            self.knockback_y -= self.gravity * dt

            # 바닥에 닿으면 넉백 종료
            if self.y <= self.base_y:
                self.y = self.base_y
                self.is_knockback = False

        # 상태 머신 업데이트
        self.state_machine.update()

        # 자동 바라보기 적용
        self.auto_facing()

        # 위치 보정
        self._clamp_x_position()

        if not self.is_jumping and not self.is_knockback:
            self.y = self.base_y


    def draw(self):
        self.state_machine.draw()

        # # Pushbox
        # if self.pushbox is not None:
        #     draw_rectangle(*self.get_pushbox_screen())
        #
        # # Hurtbox
        # for hb in self.hurtboxes:
        #     draw_rectangle(*self.world_to_screen_box(hb, use_face_dir=False))

        # Hitbox
        for hb in self.hitboxes:
            draw_rectangle(*self.world_to_screen_box(hb, use_face_dir=True))

        # # get_bb
        # draw_rectangle(*self.get_bb())

    # push, hit, hurt box 위치 변환 함수
    def get_pushbox_screen(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        l, b, r, t = self.get_pushbox_world()

        sl = (l - cx) * s
        sb = (b - cy) * s
        sr = (r - cx) * s
        st = (t - cy) * s

        return (sl, sb, sr, st)

    def world_to_screen_box(self, box, use_face_dir):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        l, b, r, t = self.get_world_box(box, use_face_dir)

        sl = (l - cx) * s
        sb = (b - cy) * s
        sr = (r - cx) * s
        st = (t - cy) * s

        return (sl, sb, sr, st)

    def handle_event(self, event):
        # 키 입력 기록
        if event.type == SDL_KEYDOWN:
            if self.index == 1 and event.key in (SDLK_w, SDLK_a, SDLK_d, SDLK_s, SDLK_k, SDLK_l, SDLK_j, SDLK_u, SDLK_i, SDLK_o):
                self.pressed_keys.add(event.key)
            elif self.index == 2 and event.key in (SDLK_UP, SDLK_LEFT, SDLK_RIGHT, SDLK_DOWN, SDLK_KP_2, SDLK_KP_3, SDLK_KP_1,SDLK_KP_4, SDLK_KP_5, SDLK_KP_6):
                self.pressed_keys.add(event.key)

        elif event.type == SDL_KEYUP:
            if self.index == 1 and event.key in (SDLK_w, SDLK_a, SDLK_d, SDLK_s, SDLK_k, SDLK_l, SDLK_j, SDLK_u, SDLK_i, SDLK_o):
                self.pressed_keys.discard(event.key)
            elif self.index == 2 and event.key in (SDLK_UP, SDLK_LEFT, SDLK_RIGHT, SDLK_DOWN, SDLK_KP_2, SDLK_KP_3, SDLK_KP_1,SDLK_KP_4, SDLK_KP_5, SDLK_KP_6):
                self.pressed_keys.discard(event.key)

        self.state_machine.handle_state_event(('INPUT', event))
        self._update_state()

    # ----------------------------------------------------
    # 점프 관련
    # ----------------------------------------------------
    def do_double_jump(self):
        if self.jump_count <= 0:
            return False
        self.jump_count -= 1
        self.is_jumping = True
        self.jump_velocity = self.jump_speed
        self.frame = 0
        if self.index == 1:
            self.pressed_keys.discard(SDLK_k)
        else:
            self.pressed_keys.discard(SDLK_KP_2)
        return True

    # ----------------------------------------------------
    # 유틸 함수들
    # ----------------------------------------------------
    def _clamp_x_position(self):
        self.x = clamp(25, self.x, 1375)

    def get_pushbox_world(self):
        ox, oy, w, h = self.pushbox
        x1 = self.x + ox
        y1 = self.y + oy
        return (x1, y1, x1 + w, y1 + h)

    def get_world_box(self, box, use_face_dir=True):
        ox, oy, w, h = box

        if use_face_dir and self.face_dir == -1:
            # 왼쪽 보고 있을 때는 좌우 반전
            x1 = self.x - ox - w
        else:
            x1 = self.x + ox

        y1 = self.y + oy
        return (x1, y1, x1 + w, y1 + h)

    @staticmethod
    def box_intersect(a, b):
        ax1, ay1, ax2, ay2 = a
        bx1, by1, bx2, by2 = b
        return not (ax2 < bx1 or bx2 < ax1 or ay2 < by1 or by2 < ay1)

    def resolve_pushbox(self, other):
        if self.pushbox is None or other.pushbox is None:
            return

        A = self.get_pushbox_world()
        B = other.get_pushbox_world()

        if not self.box_intersect(A, B):
            return

        # 박스 중심 좌표
        ax = (A[0] + A[2]) / 2
        bx = (B[0] + B[2]) / 2

        # 겹치는 순간의 x축 오버랩 구하기
        overlap = min(A[2] - B[0], B[2] - A[0])

        # 두 캐릭터가 겹친 방향에 따라 밀기
        if ax < bx:
            self.x -= overlap / 2
            other.x += overlap / 2
        else:
            self.x += overlap / 2
            other.x -= overlap / 2

    def get_bb(self):
        return self.x - 1000, self.y - 40, self.x + 1000, self.y + 1000

    def auto_facing(self):
        import play_mode

        # 게임 오버면 더 이상 방향 안 바꿈
        if play_mode.game_over:
            return

        # 현재 상태가 공격/피격/넘어짐/승리포즈면 방향 고정
        if isinstance(self.state_machine.cur_state, (
                Dash, Jump, Attack, Upattack, Downattack,
                Attack2, Attack3, SpecialAttack, JumpAttack, JumpDownAttack,
                Hit, Knockdown, Winpose, GuardHit
        )):
            return

        # 상대 플레이어 찾기
        other = None
        if self.index == 1:
            other = play_mode.common.player2
        else:
            other = play_mode.common.player1

        # 혹시 아직 로딩 전이면
        if other is None:
            return

        # x 좌표 비교해서 자동 방향 설정
        if self.x < other.x:
            self.face_dir = 1  # 오른쪽 바라보기
        else:
            self.face_dir = -1  # 왼쪽 바라보기


    # ----------------------------------------------------
    # 데미지 처리
    # ----------------------------------------------------
    def apply_hit(self, attacker, damage, hit_x, hit_y):
        import play_mode
        from effect import Effectluffy_special, Effectluffy
        import game_world
        # 다운 or 기상 중 → 데미지 안 받음
        if isinstance(self.state_machine.cur_state, Standup):
            return

        if attacker.hit_once:
            return

        attacker.hit_once = True

        if self.is_guarding:
            # 기본 넉백
            knock_power = 120  # 넉백 속도
            self.hit_knockback = knock_power if attacker.face_dir == 1 else -knock_power
            self.state_machine.change_state(self.GuardHit)
            return

        # 데미지 적용
        self.hp -= damage
        self.x -= 10 # 피격 시 위치 그대로
        print(f"Player {self.index} HP: {self.hp}")

        # 게이지 증가량 (데미지 비례)
        attacker_gain = damage * 2  # 공격자가 더 많이 얻음
        victim_gain = damage  # 피격자는 조금

        # 게이지 적용 (최대값 체크)
        if not isinstance(attacker.state_machine.cur_state, SpecialAttack):
            attacker.super_gauge = min(attacker.super_max, attacker.super_gauge + attacker_gain)
            self.super_gauge = min(self.super_max, self.super_gauge + victim_gain)

        # 넉다운인지 히트인지 구분, 슬로우 모션
        if damage >= 20:
            # 슈퍼 넉다운
            power_x = 1200
            power_y = 400
            self.knockback_x = power_x if attacker.face_dir == 1 else -power_x
            self.knockback_y = power_y
            self.is_knockback = True
            self.is_jumping = True
            game_world.add_object(Effectluffy_special(hit_x, hit_y), 3)
            self.state_machine.change_state(self.Knockdown)
            play_mode.start_slow_motion(duration=0.015, scale=0.05)

        elif damage >= 10 and damage < 20:
            # 넉다운
            power_x = 600
            power_y = 400
            self.knockback_x = power_x if attacker.face_dir == 1 else -power_x
            self.knockback_y = power_y
            self.is_knockback = True
            self.is_jumping = True
            game_world.add_object(Effectluffy(hit_x, hit_y), 3)
            self.state_machine.change_state(self.Knockdown)
            play_mode.start_slow_motion(duration=0.015, scale=0.05)

        else: # damage < 10
            if self.y <= self.base_y:
                # 기본 넉백
                knock_power = 120  # 넉백 속도
                self.hit_knockback = knock_power if attacker.face_dir == 1 else -knock_power

                game_world.add_object(Effectluffy(hit_x, hit_y), 3)
                self.state_machine.change_state(self.Hit)
            else: # 공중일땐 날라가기
                # 넉다운
                power_x = 600
                power_y = 400
                self.knockback_x = power_x if attacker.face_dir == 1 else -power_x
                self.knockback_y = power_y
                self.is_knockback = True
                self.is_jumping = True
                game_world.add_object(Effectluffy(hit_x, hit_y), 3)
                self.state_machine.change_state(self.Knockdown)

        if self.hp <= 0:
            self.hp = 0
            print(f"Player {self.index} KO!")

            # 넉백 (공중에서 날아가기)
            power_x = 1200
            power_y = 400

            self.knockback_x = power_x if attacker.face_dir == 1 else -power_x
            self.knockback_y = power_y

            self.is_knockback = True
            self.is_jumping = True  # 공중 판정
            self.is_grounded = False  # 바닥 아님

            self.state_machine.change_state(self.Knockdown)
            play_mode.start_slow_motion(duration=0.015, scale=0.05)
            # 승리자 승리 포즈
            attacker.state_machine.change_state(attacker.Winpose)

            # 히트 시 둘 다 서로 바라보게
            if self.x < attacker.x:
                self.face_dir = 1  # 피격자
                attacker.face_dir = -1  # 공격자
            else:
                self.face_dir = -1
                attacker.face_dir = 1

            # 게임 오버 설정
            import play_mode
            play_mode.game_over = True
            play_mode.winner = attacker.index
            play_mode.end_time = get_time()

    def handle_collision(self, group, other):

        # -------------------------
        # 1) 바닥 충돌
        # -------------------------
        if group in ('player1:floor', 'player2:floor'):
            self.is_grounded = True
            self.y = self.base_y
            self.is_jumping = False
            self.jump_velocity = 0
            self.jump_count = 2

            if self.index == 1:
                self.pressed_keys.discard(SDLK_k)
            else:
                self.pressed_keys.discard(SDLK_KP_2)

            self._update_state()

            if isinstance(self.state_machine.cur_state, JumpDownAttack):
                self.state_machine.change_state(self.IDLE)
            return

        # -------------------------
        # 2) Pushbox 충돌 처리 (근접일 때만)
        # -------------------------
        if group in ('player1:player2', 'player2:player1'):
            if self.pushbox is not None and other.pushbox is not None:
                self.resolve_pushbox(other)


            if len(self.hitboxes) > 0 and len(other.hurtboxes) > 0:
                for hb in self.hitboxes:
                    hb_world = self.get_world_box(hb, use_face_dir=True)
                    for hurt in other.hurtboxes:
                        hurt_world = other.get_world_box(hurt, use_face_dir=False)
                        if self.box_intersect(hb_world, hurt_world):

                            # 충돌 영역 중앙 좌표 계산
                            ax1, ay1, ax2, ay2 = hb_world
                            bx1, by1, bx2, by2 = hurt_world

                            ix1 = max(ax1, bx1)
                            iy1 = max(ay1, by1)
                            ix2 = min(ax2, bx2)
                            iy2 = min(ay2, by2)

                            hit_x = (ix1 + ix2) / 2.0
                            hit_y = (iy1 + iy2) / 2.0

                            damage = getattr(self.state_machine.cur_state, "damage", 0)

                            if not self.hit_once:
                                other.apply_hit(self, damage, hit_x, hit_y)

                            return


# =========================================================
# STATE CLASSES
# =========================================================

# start pose
start_pose_time_per_action = 2.5
start_pose_action_per_time = 1.0 / start_pose_time_per_action
start_pose_frames_per_action = 13
start_pose_frame_per_second = start_pose_frames_per_action * start_pose_action_per_time

start_pose_frame_data = [
    [17, 3861, 57, 66],
    [91, 3861, 94, 93],
    [203, 3861, 107, 94],
    [321, 3861, 134, 86],
    [474, 3861, 147, 87],
    [646, 3861, 101, 86],
    [774, 3861, 101, 83],
    [891, 3861, 153, 86],
    [18, 3748, 129, 86],
    [176, 3748, 108, 94],
    [315, 3748, 94, 94],
    [430, 3748, 58, 66],
    [515, 3748, 51, 66],
]

class Startpose:
    def __init__(self, boy):
        self.boy = boy

    def enter(self, e=None):
        self.boy.frame = 0
        self.boy.dir = 0

    def exit(self, e=None):
        pass

    def do(self):
        self.boy.frame += start_pose_frame_per_second * game_framework.frame_time

        if self.boy.frame >= len(start_pose_frame_data):
            # 시작 모션 끝남
            self.boy.frame = len(start_pose_frame_data) - 1

            # 다음 단계로 진행
            self.boy.state_machine.change_state(self.boy.IDLE)
            play_mode.notify_start_pose_done(self.boy.index)

        if self.boy.frame >= len(start_pose_frame_data):
            self.boy.frame = len(start_pose_frame_data)
            self.boy.start_pose_finished = True

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        frame = int(self.boy.frame)
        if frame >= len(start_pose_frame_data):
            frame = len(start_pose_frame_data) - 1

        x, y, w, h = start_pose_frame_data[frame]

        if self.boy.face_dir == 1:
            if self.boy.frame < 1:
                self.boy.image.clip_draw(x, y, w, h, sx, sy, 100 * s, 100 * s)
            elif self.boy.frame < 11:
                self.boy.image.clip_draw(x, y, w, h, sx, sy, 150*s, 150*s)
            else:
                self.boy.image.clip_draw(x, y, w, h, sx, sy, 100 * s, 100 * s)
        else:
            if self.boy.frame < 1:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy, 100 * s, 100 * s)
            elif self.boy.frame < 11:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h',sx, sy, 150*s, 150*s)
            else:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy, 100 * s, 100 * s)



# Idle
idle_time_per_action = 0.5
idle_action_per_time = 1.0 / idle_time_per_action
idle_frames_per_action = 6
idle_frame_per_second = idle_frames_per_action * idle_action_per_time

idle_frame_data = [
    [635, 3745, 63, 67],
    [702, 3745, 50, 62],
    [769, 3745, 52, 62],
    [831, 3745, 55, 63],
    [894, 3745, 53, 62],
    [955, 3745, 55, 66],
]


class Idle:
    def __init__(self, boy):
        self.boy = boy

    def enter(self, e=None):
        self.boy.dir = 0
        self.boy.frame = 0

    def exit(self, e=None):
        pass

    def do(self):
        self.boy.frame = (self.boy.frame + idle_frame_per_second * game_framework.frame_time) % 6

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        frame_int = int(self.boy.frame)

        x, y, w, h = idle_frame_data[frame_int]

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, sx, sy, 80*s, 95*s)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy, 80*s, 95*s)


# Run
pixel_per_meter = (10.0 / 0.3)
run_speed_kmph = 30.0
run_speed_mpm = (run_speed_kmph * 1000.0 / 60.0)
run_speed_mps = (run_speed_mpm / 60.0)
run_speed_pps = (run_speed_mps * pixel_per_meter)

run_time_per_action = 0.8
run_action_per_time = 1.0 / run_time_per_action
run_frames_per_action = 6
run_frame_per_second = run_frames_per_action * run_action_per_time

run_frame_data = [
    [32, 3650, 52, 56],
    [91, 3650, 67, 49],
    [176, 3650, 58, 56],
    [252, 3650, 49, 55],
    [311, 3650, 67, 50],
    [390, 3650, 65, 56]
]


class Run:
    def __init__(self, boy):
        self.boy = boy

    def enter(self, e=None):
        self.boy.frame = 0

    def exit(self, e=None):
        pass

    def do(self):
        self.boy.frame = (self.boy.frame + run_frame_per_second * game_framework.frame_time) % 6
        self.boy.x += self.boy.dir * run_speed_pps * game_framework.frame_time

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        frame_int = int(self.boy.frame)

        x, y, w, h = run_frame_data[frame_int]

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, sx, sy, 90*s, 80*s)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy, 90*s, 80*s)


# Dash
dash_time_per_action = 0.3
dash_action_per_time = 1.0 / dash_time_per_action
dash_frames_per_action = 2
dash_frame_per_second = dash_frames_per_action * dash_action_per_time
dash_frame_data = [
    [797, 3646, 58, 62],
    [877, 3646, 55, 62],
]


class Dash:
    def __init__(self, boy):
        self.boy = boy

    def enter(self, e=None):
        self.boy.frame = 0
        self.boy.dash_start_time = get_time()
        self.boy.last_dash_time = get_time()
        # 대쉬 중 pushbox 제거 (서로 통과)
        self.boy.pushbox = None

    def exit(self, e=None):
        # pushbox 원래 값 복구
        self.boy.pushbox = (-20, -40, 40, 80)

        if self.boy.index == 1:
            self.boy.pressed_keys.discard(SDLK_l)
        else:
            self.boy.pressed_keys.discard(SDLK_KP_3)

    def do(self):
        dt = game_framework.frame_time

        self.boy.x += self.boy.face_dir * self.boy.dash_speed * dt
        self.boy.frame = (self.boy.frame + dash_frame_per_second * dt) % 2

        if get_time() - self.boy.dash_start_time >= self.boy.dash_duration:
            self.boy.state_machine.change_state(self.boy.IDLE)

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        frame_int = int(self.boy.frame)

        x, y, w, h = dash_frame_data[frame_int]

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, sx, sy - 5, 100*s, 100*s)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy - 5, 100*s, 100*s)


# Guard
guard_frame_data = [
    [541, 3646, 50, 64],
    [603, 3646, 45, 63],
]


class Guard:
    def __init__(self, boy):
        self.boy = boy
        self.state = 'enter'
        self.time = 0

    def enter(self, e=None):
        self.boy.dir = 0
        self.boy.frame = 0

        if self.boy.skip_guard_enter:
            self.state = 'hold'
            self.boy.skip_guard_enter = False
            self.boy.is_guarding = True
            return

        self.state = 'enter'
        self.time = get_time()
        self.boy.is_guarding = True

    def exit(self, e=None):
        self.boy.is_guarding = False
        pass

    def do(self):
        if self.state == 'enter':
            self.boy.frame = 0
            if get_time() - self.time > 0.12:
                self.state = 'hold'
        elif self.state == 'hold':
            self.boy.frame = 1

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        frame_int = int(self.boy.frame)

        x, y, w, h = guard_frame_data[frame_int]

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, sx, sy - 7, 90*s, 90*s)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy - 7, 90*s, 90*s)

hit_duration = 0.5
guard_hit_frame_data = [
    [603, 3646, 45, 63],
]
class GuardHit:
    def __init__(self, boy):
        self.boy = boy
        self.timer = 0
        self.state = 'hold'

    def enter(self, e=None):
        self.timer = 0
        self.boy.frame = 0
        self.boy.dir = 0  # 이동 중지
        self.knockback_speed = self.boy.hit_knockback
        self.knockback_decay = 70  # 점점 감소시키는 감속 값

    def exit(self, e=None):
        self.state = 'hold'
        pass

    def do(self):
        dt = game_framework.frame_time
        self.timer += dt

        # 부드러운 넉백 이동
        self.boy.x += self.knockback_speed * dt

        # 감속 처리
        if self.knockback_speed > 0:
            self.knockback_speed -= self.knockback_decay * dt
            if self.knockback_speed < 0:
                self.knockback_speed = 0
        else:
            self.knockback_speed += self.knockback_decay * dt
            if self.knockback_speed > 0:
                self.knockback_speed = 0

        if self.timer >= hit_duration:
            self.boy.is_guarding = True
            self.boy.skip_guard_enter = True
            self.boy.state_machine.change_state(self.boy.Guard)

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        frame_int = int(self.boy.frame)

        x, y, w, h = guard_hit_frame_data[frame_int]

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, sx, sy - 7, 90 * s, 90 * s)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy - 7, 90 * s, 90 * s)



# Attack (지상 기본 공격)
attack_time_per_action = 0.5
attack_action_per_time = 1.0 / attack_time_per_action
attack_frames_per_action = 3
attack_frame_per_second = attack_frames_per_action * attack_action_per_time

attack_frame_data = [
    [40, 3215, 52, 66],
    [107, 3215, 49, 70],
    [165, 3215, 74, 66],
    [244, 3215, 67, 66],
    [330, 3215, 50, 63],
    [387, 3215, 47, 62],
]

# Attack용 히트박스 데이터
attack_hitbox_data = [
    [],                          # frame 0 (시동)
    [(20, -10, 25, 20)],         # frame 1 (실제 히트)
    [(25, -10, 25, 20)],         # frame 2 (막타)
]

class Attack:
    def __init__(self, boy):
        self.boy = boy
        self.damage = 4  # 기본 공격 데미지

    def enter(self, e):
        self.boy.frame = 0
        self.boy.dir = 0  # 공격 중에는 이동 X
        self.boy.hit_once = False  # 이번 공격은 아직 히트시키지 않음

    def exit(self, e):
        if self.boy.index == 1:
            self.boy.pressed_keys.discard(SDLK_j)
        else:
            self.boy.pressed_keys.discard(SDLK_KP_1)

    def do(self):
        dt = game_framework.frame_time

        forward_speed = 100
        self.boy.x += self.boy.face_dir * forward_speed * dt

        self.boy.frame += attack_frame_per_second * dt

        # 히트박스 설정
        frame_int = int(self.boy.frame)
        self.boy.hitboxes = []
        if frame_int < len(attack_hitbox_data):
            for hb in attack_hitbox_data[frame_int]:
                self.boy.hitboxes.append(hb)

        if self.boy.frame >= 3:
            self.boy.frame = 0
            self.boy.state_machine.change_state(self.boy.IDLE)
            return

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        frame_int = int(self.boy.frame)
        if frame_int >= 3:
            frame_int = 2
        x, y, w, h = attack_frame_data[frame_int]

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, sx + 10, sy - 5, 100*s, 80*s)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx - 10, sy - 5, 100*s, 80*s)


# Upattack (위 공격)
Upattack_time_per_action = 1
Upattack_action_per_time = 1.0 / Upattack_time_per_action
Upattack_frames_per_action = 5
Upattack_frame_per_second = Upattack_frames_per_action * Upattack_action_per_time
Upattack_frame_data = [
    [593, 3006, 45, 62],
    [666, 3006, 56, 56],
    [746, 3006, 55, 80],
    [816, 3006, 63, 75],
    [892, 3006, 57, 73],
]

upattack_hitbox_data = [
    [],
    [],
    [],
    [(10, 20, 40, 40)],
    [(75, 85, 40, 40)],
    [],
    [],
    [],
]

class Upattack:
    def __init__(self, boy):
        self.boy = boy
        self.damage = 6

    def enter(self, e):
        self.boy.frame = 0
        self.boy.dir = 0
        self.boy.hit_once = False

    def exit(self, e):
        if self.boy.index == 1:
            self.boy.pressed_keys.discard(SDLK_u)
        else:
            self.boy.pressed_keys.discard(SDLK_KP_4)

    def do(self):
        dt = game_framework.frame_time

        # forward_speed = 100
        # self.boy.x += self.boy.face_dir * forward_speed * dt

        self.boy.frame += Upattack_frame_per_second * dt

        # 히트박스 설정
        frame_int = int(self.boy.frame)
        self.boy.hitboxes = []
        if frame_int < len(upattack_hitbox_data):
            for hb in upattack_hitbox_data[frame_int]:
                self.boy.hitboxes.append(hb)

        if self.boy.frame >= 5:
            self.boy.frame = 0
            self.boy.state_machine.change_state(self.boy.IDLE)
            return

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        frame_int = int(self.boy.frame)

        if frame_int >= 5:
            frame_int = 4
        x, y, w, h = Upattack_frame_data[frame_int]

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, sx, sy, 90*s, 80*s)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy, 90*s, 80*s)

# Downattack (아래 공격)
Downattack_time_per_action = 1
Downattack_action_per_time = 1.0 / Downattack_time_per_action
Downattack_frames_per_action = 7
Downattack_frame_per_second = Downattack_frames_per_action * Downattack_action_per_time
Downattack_frame_data = [
    [400, 3116, 44, 49],
    [464, 3116, 57, 71],
    [547, 3116, 38, 45],
    [600, 3116, 50, 57],
    [672, 3116, 37, 67],
    [724, 3116, 56, 55],
    [791, 3116, 56, 54],
]
downattack_hitbox_data = [
    [],
    [],
    [(0, 0, 110, 20)],
    [(0, 0, 130, 20)],
    [],
    [],
    [],
]


class Downattack:
    def __init__(self, boy):
        self.boy = boy
        self.damage = 8

    def enter(self, e):
        self.boy.frame = 0
        self.boy.dir = 0
        self.boy.hit_once = False

    def exit(self, e):
        if self.boy.index == 1:
            self.boy.pressed_keys.discard(SDLK_i)
        else:
            self.boy.pressed_keys.discard(SDLK_KP_5)



    def do(self):
        dt = game_framework.frame_time

        forward_speed = 30
        self.boy.x += self.boy.face_dir * forward_speed * dt

        self.boy.frame += Downattack_frame_per_second * dt

        # 히트박스 설정
        frame_int = int(self.boy.frame)
        self.boy.hitboxes = []
        if frame_int < len(downattack_hitbox_data):
            for hb in downattack_hitbox_data[frame_int]:
                self.boy.hitboxes.append(hb)

        if self.boy.frame >= 7:
            self.boy.frame = 0
            self.boy.state_machine.change_state(self.boy.IDLE)
            return

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        frame_int = int(self.boy.frame)
        if frame_int >= 7:
            frame_int = 6
        x, y, w, h = Downattack_frame_data[frame_int]

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, sx-50, sy, 90*s, 80*s)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx+50, sy, 90*s, 80*s)



# Attack2
attack2_time_per_action = 0.8
attack2_action_per_time = 1.0 / attack2_time_per_action
attack2_frames_per_action = 4
attack2_frame_per_second = attack2_frames_per_action * attack2_action_per_time

attack2_frame_data = [
    [497, 3215, 48, 62],
    [561, 3215, 63, 60],
    [630, 3215, 62, 56],
    [599, 3215, 54, 56],
]

attack2_hitbox_data = [
    [],
    [],
    [(25, -35, 75, 75)],
    [(25, -35, 75, 75)],
    [(25, -35, 75, 75)],
    [(25, -35, 75, 75)],
]

class Attack2:
    def __init__(self, boy):
        self.boy = boy
        self.damage = 10  # 기본 공격 데미지

    def enter(self, e):
        self.boy.frame = 0
        self.boy.dir = 0  # 공격 중에는 이동 X
        self.boy.hit_once = False  # 이번 공격은 아직 히트시키지 않음

    def exit(self, e):
        if self.boy.index == 1:
            self.boy.pressed_keys.discard(SDLK_u)
        else:
            self.boy.pressed_keys.discard(SDLK_KP_4)

    def do(self):
        dt = game_framework.frame_time

        forward_speed = 30
        self.boy.x += self.boy.face_dir * forward_speed * dt

        self.boy.frame += attack2_frame_per_second * dt

        # 히트박스 설정
        frame_int = int(self.boy.frame)
        self.boy.hitboxes = []
        if frame_int < len(attack2_hitbox_data):
            for hb in attack2_hitbox_data[frame_int]:
                self.boy.hitboxes.append(hb)

        if self.boy.frame >= 4:
            self.boy.frame = 0
            self.boy.state_machine.change_state(self.boy.IDLE)
            return

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        frame_int = int(self.boy.frame)
        if frame_int >= 4:
            frame_int = 3
        x, y, w, h = attack2_frame_data[frame_int]

        if self.boy.face_dir == 1:
            if self.boy.frame < 2:
                self.boy.image.clip_draw(x, y, w, h, sx, sy, 90*s, 80*s)
            else:
                self.boy.image.clip_draw(x, y, w, h, sx+50, sy+10, 200 * s, 90 * s)
        else:
            if self.boy.frame < 2:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy, 90*s, 80*s)
            else:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx-50, sy+10, 200*s, 90*s)




# Attack3
attack3_time_per_action = 1
attack3_action_per_time = 1.0 / attack3_time_per_action
attack3_frames_per_action = 5
attack3_frame_per_second = attack3_frames_per_action * attack3_action_per_time

attack3_frame_data = [
    [42, 3116, 43, 49],
    [94, 3116, 48, 38],
    [155, 3116, 54, 41],
    [220, 3116, 54, 68],
    [288, 3116, 57, 64],
]

attack3_hitbox_data = [
    [],
    [],
    [],
    [],
    [(0, -20, 130, 40)],
    [],
    [],
    [],
]

class Attack3:
    def __init__(self, boy):
        self.boy = boy
        self.damage = 10  # 기본 공격 데미지

    def enter(self, e):
        self.boy.frame = 0
        self.boy.dir = 0  # 공격 중에는 이동 X
        self.boy.hit_once = False  # 이번 공격은 아직 히트시키지 않음

    def exit(self, e):
        if self.boy.index == 1:
            self.boy.pressed_keys.discard(SDLK_i)
        else:
            self.boy.pressed_keys.discard(SDLK_KP_5)

    def do(self):
        dt = game_framework.frame_time

        forward_speed = 50
        self.boy.x += self.boy.face_dir * forward_speed * dt

        self.boy.frame += attack3_frame_per_second * dt

        # 히트박스 설정
        frame_int = int(self.boy.frame)
        self.boy.hitboxes = []
        if frame_int < len(attack3_hitbox_data):
            for hb in attack3_hitbox_data[frame_int]:
                self.boy.hitboxes.append(hb)

        if self.boy.frame >= 5:
            self.boy.frame = 0
            self.boy.state_machine.change_state(self.boy.IDLE)
            return

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        frame_int = int(self.boy.frame)
        if frame_int >= 5:
            frame_int = 4
        x, y, w, h = attack3_frame_data[frame_int]

        if self.boy.face_dir == 1:
            if self.boy.frame < 1:
                self.boy.image.clip_draw(x, y, w, h, sx, sy, 90*s, 80*s)
            elif self.boy.frame < 2:
                self.boy.image.clip_draw(x, y, w, h, sx, sy, 150*s, 80*s)
            elif self.boy.frame < 3:
                self.boy.image.clip_draw(x, y, w, h, sx, sy, 200*s, 80*s)
            elif self.boy.frame < 4:
                self.boy.image.clip_draw(x, y, w, h, sx, sy, 150*s, 80*s)
            elif self.boy.frame < 5:
                self.boy.image.clip_draw(x, y, w, h, sx+100, sy, 180*s, 80*s)
            elif self.boy.frame < 6:
                self.boy.image.clip_draw(x, y, w, h, sx+50, sy, 150 * s, 80 * s)
            elif self.boy.frame < 7:
                self.boy.image.clip_draw(x, y, w, h, sx, sy, 120 * s, 80 * s)
            else:
                self.boy.image.clip_draw(x, y, w, h, sx, sy, 90 * s, 80 * s)
        else:
            if self.boy.frame < 1:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy, 90*s, 80*s)
            elif self.boy.frame < 2:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy, 150*s, 80*s)
            elif self.boy.frame < 3:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy, 200*s, 80*s)
            elif self.boy.frame < 4:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy, 150*s, 80*s)
            elif self.boy.frame < 5:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx - 100, sy, 180*s, 80*s)
            elif self.boy.frame < 6:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx - 50, sy, 150*s, 80*s)
            elif self.boy.frame < 7:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy, 120*s, 80*s)
            else:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy, 90*s, 80*s)


# Jump
jump_frame_data = [
    [100, 3422, 43, 73],
    [186, 3422, 57, 71],
]


class Jump:
    def __init__(self, boy):
        self.boy = boy

    def enter(self, e=None):
        if not self.boy.is_jumping:
            self.boy.is_jumping = True
            self.boy.frame = 0

            self.boy.jump_count -= 1
            self.boy.jump_velocity = self.boy.jump_speed
        else:
            self.boy.frame = 0

    def exit(self, e=None):
        pass

    def do(self):
        dt = game_framework.frame_time

        self.boy.y += self.boy.jump_velocity * dt
        self.boy.jump_velocity -= self.boy.gravity * dt

        self.boy.x += self.boy.dir * run_speed_pps * dt

        if self.boy.jump_velocity > 0:
            self.boy.frame = 0
        else:
            self.boy.frame = 1

        if self.boy.y <= self.boy.base_y and self.boy.is_jumping:
            self.boy.state_machine.change_state(self.boy.IDLE)

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        frame_int = int(self.boy.frame)
        x, y, w, h = jump_frame_data[frame_int]
        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, sx, sy, 80*s, 95*s)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy, 80*s, 95*s)


# JumpAttack (점프 공격)
jump_attack_time_per_action = 0.5
jump_attack_action_per_time = 1.0 / jump_attack_time_per_action
jump_attack_frames_per_action = 5
jump_attack_frame_per_second = jump_attack_frames_per_action * jump_attack_action_per_time

jump_attack_frame_data = [
    [434, 3422, 56, 48],
    [508, 3422, 58, 59],
    [577, 3422, 57, 60],
    [648, 3422, 61, 58],
    [718, 3422, 56, 54],
]
jump_attack_hitbox_data = [
    [],
    [],
    [(-25, -140, 40, 40)],
    [],
    [],
    [],
]


class JumpAttack:
    def __init__(self, boy):
        self.boy = boy
        self.damage = 8

    def enter(self, e):
        self.boy.frame = 0
        self.boy.gravity = 0
        self.boy.jump_velocity = 0
        self.boy.hit_once = False

    def exit(self, e):
        self.boy.gravity = 2000

        if self.boy.index == 1:
            self.boy.pressed_keys.discard(SDLK_j)
        else:
            self.boy.pressed_keys.discard(SDLK_KP_1)

    def do(self):
        dt = game_framework.frame_time

        self.boy.y += self.boy.jump_velocity * dt
        self.boy.jump_velocity -= self.boy.gravity * dt
        self.boy.x += self.boy.dir * run_speed_pps * dt

        self.boy.frame += jump_attack_frame_per_second * dt

        # 히트박스 설정
        frame_int = int(self.boy.frame)
        self.boy.hitboxes = []
        if frame_int < len(jump_attack_hitbox_data):
            for hb in jump_attack_hitbox_data[frame_int]:
                self.boy.hitboxes.append(hb)

        if self.boy.frame >= jump_attack_frames_per_action:
            self.boy.frame = 0
            if self.boy.is_jumping:
                self.boy.state_machine.change_state(self.boy.Jump)
            else:
                self.boy.state_machine.change_state(self.boy.IDLE)
            return

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        frame_int = int(self.boy.frame)
        if frame_int >= jump_attack_frames_per_action:
            frame_int = jump_attack_frames_per_action - 1
        x, y, w, h = jump_attack_frame_data[frame_int]

        if self.boy.face_dir == 1:
            if self.boy.frame < 1:
                self.boy.image.clip_draw(x, y, w, h, sx, sy, 80 * s, 90 * s)
            elif self.boy.frame < 2:
                self.boy.image.clip_draw(x, y, w, h, sx, sy +10, 80 * s, 60 * s)
            elif self.boy.frame < 3:
                self.boy.image.clip_draw(x, y, w, h, sx, sy-70, 80 * s, 200 * s)
            elif self.boy.frame < 4:
                self.boy.image.clip_draw(x, y, w, h, sx, sy-20, 80 * s, 180 * s)
            else:
                self.boy.image.clip_draw(x, y, w, h, sx, sy, 80 * s, 90 * s)
        else:
            if self.boy.frame < 1:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy, 80 * s, 90 * s)
            elif self.boy.frame < 2:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy + 10, 80 * s, 60 * s)
            elif self.boy.frame < 3:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy - 70, 80*s, 200*s)
            elif self.boy.frame < 4:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy - 20, 100 * s, 180 * s)
            else:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy, 80 * s, 90 * s)



# JumpDownAttack (점프 아래 공격)
jump_down_attack_time_per_action = 0.5
jump_down_attack_action_per_time = 1.0 / jump_down_attack_time_per_action
jump_down_attack_frames_per_action = 2
jump_down_attack_frame_per_second = jump_down_attack_frames_per_action * jump_down_attack_action_per_time

jump_down_attack_frame_data = [
    [41, 3318, 45, 66],
    [98, 3318, 57, 59],
    [170, 3318, 56, 52],
]
jump_down_attack_hitbox_data = [
    [(10, -40, 40, 40)],
    [(10, -40, 40, 40)],
]


class JumpDownAttack:
    def __init__(self, boy):
        self.boy = boy
        self.damage = 10
        self.fall_speed = 600  # 강하 속도

    def enter(self, e):
        self.boy.frame = 0
        self.boy.jump_velocity = -self.fall_speed
        self.boy.hit_once = False

        # ====== 표창 발사 =====
        dir = self.boy.face_dir
        shuriken = Shuriken(self.boy.x + dir * 30, self.boy.y, dir, self.boy)
        game_world.add_object(shuriken, 3)

    def exit(self, e):
        if self.boy.index == 1:
            self.boy.pressed_keys.discard(SDLK_j)
            self.boy.pressed_keys.discard(SDLK_s)
        else:
            self.boy.pressed_keys.discard(SDLK_KP_1)
            self.boy.pressed_keys.discard(SDLK_DOWN)

    def do(self):
        dt = game_framework.frame_time

        self.boy.y += self.boy.jump_velocity * dt
        self.boy.x += self.boy.face_dir * run_speed_pps * dt * 2

        self.boy.frame += jump_down_attack_frame_per_second * dt

        if self.boy.frame >= jump_down_attack_frames_per_action:
            self.boy.frame = jump_down_attack_frames_per_action - 1

        # 히트박스 설정
        frame_int = int(self.boy.frame)
        self.boy.hitboxes = []
        if frame_int < len(jump_down_attack_hitbox_data):
            for hb in jump_down_attack_hitbox_data[frame_int]:
                self.boy.hitboxes.append(hb)

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        frame_int = int(self.boy.frame)
        if frame_int >= jump_down_attack_frames_per_action:
            frame_int = jump_down_attack_frames_per_action - 1

        x, y, w, h = jump_down_attack_frame_data[frame_int]

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, sx, sy, 120*s, 125*s)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy, 120*s, 125*s)


# Special Attack
special_attack_time_per_action = 1
special_attack_action_per_time = 1.0 / special_attack_time_per_action
special_attack_frames_per_action = 15
special_attack_frame_per_second = special_attack_frames_per_action * special_attack_action_per_time

special_attack_frame_data = [
    [31, 2895, 61, 61],
    [119, 2895, 58, 60],
    [204, 2895, 64, 60],
    [295, 2895, 56, 60],
    [375, 2895, 53, 57],
    [460, 2895, 49, 58],
    [539, 2895, 73, 58],
    [36, 2753, 85, 59],
    [144, 2753, 113, 73],
    [278, 2753, 94, 73],
    [398, 2753, 117, 72],
    [553, 2753, 134, 77],
    [729, 2753, 157, 94],
    [41, 2612, 188, 93],
    [288, 2612, 188, 92],
]

special_attack_hitbox_data = [
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [(-25, -35, 70, 70)],
    [(-20, -35, 70, 70)],
    [(70, -35, 70, 70)],
    [],
    [],
    [],
]

class SpecialAttack:
    def __init__(self, boy):
        self.boy = boy
        self.damage = 20

    def enter(self, e):
        self.boy.frame = 0
        self.boy.dir = 0
        self.boy.hit_once = False

    def exit(self, e):
        if self.boy.index == 1:
            self.boy.pressed_keys.discard(SDLK_o)
        else:
            self.boy.pressed_keys.discard(SDLK_KP_6)

        if self.boy.face_dir == 1:
            self.boy.x += 50
        else:
            self.boy.x -= 50

    def do(self):
        dt = game_framework.frame_time

        forward_speed = 100
        self.boy.x += self.boy.face_dir * forward_speed * dt

        self.boy.frame += special_attack_frame_per_second * dt

        # 히트박스 설정
        frame_int = int(self.boy.frame)
        self.boy.hitboxes = []
        if frame_int < len(special_attack_hitbox_data):
            for hb in special_attack_hitbox_data[frame_int]:
                self.boy.hitboxes.append(hb)

        if self.boy.frame >= 15:
            self.boy.frame = 0
            if self.boy.is_jumping:
                self.boy.state_machine.change_state(self.boy.Jump)
                self.boy.jump_velocity = 0
            else:
                self.boy.state_machine.change_state(self.boy.IDLE)
            return

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        frame_int = int(self.boy.frame)
        if frame_int >= 15:
            frame_int = 14
        x, y, w, h = special_attack_frame_data[frame_int]

        if self.boy.face_dir == 1:
            if self.boy.frame < 1:
                self.boy.image.clip_draw(x, y, w, h, sx, sy, 80 * s, 90 * s)
            elif self.boy.frame < 2:
                self.boy.image.clip_draw(x, y, w, h, sx - 50, sy, 200 * s, 80 * s)
            elif self.boy.frame < 8:
                self.boy.image.clip_draw(x, y, w, h, sx - 50, sy, 200 * s, 80 * s)
            elif self.boy.frame < 9:
                self.boy.image.clip_draw(x, y, w, h, sx - 70, sy, 200 * s, 80 * s)
            elif self.boy.frame >= 11:
                self.boy.image.clip_draw(x, y, w, h, sx + 100, sy, 80 * s, 90 * s)
            else:
                self.boy.image.clip_draw(x, y, w, h, sx + 100, sy, 180 * s, 80 * s)
        else:
            if self.boy.frame < 1:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy, 80*s, 90*s)
            elif self.boy.frame < 2:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx+50, sy, 200*s, 80*s)
            elif self.boy.frame < 8:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx+50, sy, 200*s, 80*s)
            elif self.boy.frame < 9:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx+70, sy, 200*s, 80*s)
            elif self.boy.frame >= 11:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx-70, sy, 80*s, 90*s)
            else:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx-100, sy, 200*s, 80*s)



# =========================================================
# Hit (기본 맞는 모션)
# =========================================================
hit_duration = 0.5
hit_frame_data = [
    [35, 3541, 58, 62],
]

class Hit:
    def __init__(self, boy):
        self.boy = boy
        self.timer = 0

    def enter(self, e=None):
        self.timer = 0
        self.boy.frame = 0
        self.boy.dir = 0  # 이동 중지
        self.knockback_speed = self.boy.hit_knockback
        self.knockback_decay = 70  # 점점 감소시키는 감속 값

    def exit(self, e=None):
        pass

    def do(self):
        dt = game_framework.frame_time
        self.timer += dt

        # 부드러운 넉백 이동
        self.boy.x += self.knockback_speed * dt

        # 감속 처리
        if self.knockback_speed > 0:
            self.knockback_speed -= self.knockback_decay * dt
            if self.knockback_speed < 0:
                self.knockback_speed = 0
        else:
            self.knockback_speed += self.knockback_decay * dt
            if self.knockback_speed > 0:
                self.knockback_speed = 0

        if self.timer >= hit_duration:
            self.boy.state_machine.change_state(self.boy.IDLE)

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        x, y, w, h = hit_frame_data[0]

        px = 90
        py = 80

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y , w, h, sx - 10, sy - 15, px*s, py*s)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx + 10, sy - 15, px*s, py*s)



# =========================================================
# Knockdown (다운 상태)
# =========================================================
knockdown_time_per_action = 0.3
knockdown_action_per_time = 1.0 / knockdown_time_per_action
knockdown_frames_per_action = 5
knockdown_frame_per_second = knockdown_frames_per_action * knockdown_action_per_time
knockdown_frame_data = [
    [35, 3541, 58, 62],
    [111, 3541, 46, 60],
    [180, 3541, 51, 54],
    [256, 3541, 61, 37],
    [335, 3541, 69, 28],
]

class Knockdown:
    def __init__(self, boy):
        self.boy = boy
        self.timer = 0
        self.down_time = 0.7  # 바닥에 누워 있는 시간

    def enter(self, e=None):
        self.boy.frame = 0
        self.boy.dir = 0
        self.timer = 0
        self.boy.is_jumping = False
        self.boy.jump_velocity = 0
        self.boy.is_grounded = True

        # 다운되면 pushbox 제거 → 관통 가능
        self.boy.pushbox = None

    def exit(self, e=None):
        # pushbox 복구
        self.boy.pushbox = (-20, -40, 40, 80)
        pass

    def do(self):
        dt = game_framework.frame_time
        self.boy.frame += knockdown_frame_per_second * dt

        if self.boy.frame >= len(knockdown_frame_data):
            self.boy.frame = len(knockdown_frame_data) - 1

        self.timer += dt
        if not self.boy.hp == 0:
            if self.timer >= self.down_time:
                self.boy.state_machine.change_state(self.boy.Standup)

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        frame_int = int(self.boy.frame)
        if frame_int >= len(knockdown_frame_data):
            frame_int = len(knockdown_frame_data) - 1

        x, y, w, h = knockdown_frame_data[frame_int]

        px = 80
        py = 80

        if self.boy.face_dir == 1:
            if self.boy.frame <= 9:
                self.boy.image.clip_draw(x, y, w, h, sx, sy, px*s, py*s)
            else:
                self.boy.image.clip_draw(x, y, w, h, sx, sy-50, (px+10) * s, (py-25) * s)
        else:
            if self.boy.frame <= 9:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h',sx, sy, px*s, py*s)
            else:
                self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h',sx, sy-50, (px+10)*s, (py-25)*s)



# =========================================================
# Standup (기상 상태)
# =========================================================
standup_time_per_action = 1
standup_action_per_time = 1.0 / standup_time_per_action
standup_frames_per_action = 1
standup_frame_per_second = standup_frames_per_action * standup_action_per_time
standup_frame_data = [
    [429, 3541, 52, 48],
]

class Standup:
    def __init__(self, boy):
        self.boy = boy
        self.timer = 0
        self.duration = 0.7  # 기상 시간

    def enter(self, e=None):
        self.boy.frame = 0
        self.timer = 0

    def exit(self, e=None):
        pass

    def do(self):
        dt = game_framework.frame_time
        self.timer += dt
        self.boy.frame = (self.boy.frame + standup_frame_per_second * dt) % 1


        # 기상 애니메이션 끝나면 Idle 로
        if not self.boy.hp == 0:
            if self.timer >= self.duration:
                self.boy.state_machine.change_state(self.boy.IDLE)

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        frame_int = int(self.boy.frame)
        if self.boy.frame >= 1:
            self.boy.frame = 0
        x, y, w, h = standup_frame_data[frame_int]

        px = 80
        py = 70

        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, sx, sy - 10, px*s, py*s)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy - 10, px*s, py*s)

# 승리 포즈
win_time_per_action = 1
win_action_per_time = 1.0 / win_time_per_action
win_frames_per_action = 7
win_frame_per_second = win_frames_per_action * win_action_per_time
win_frame_data = [
    [542, 3541, 53, 59],
    [614, 3541, 57, 56],
    [681, 3541, 57, 80],
    [749, 3565, 43, 69],
    [806, 3558, 40, 70],
    [864, 3541, 36, 66],
    [921, 3541, 35, 56],
    [975, 3541, 38, 56],
    [635, 3745, 63, 67],
]


class Winpose:
    def __init__(self, boy):
        self.boy = boy

    def enter(self, e=None):
        self.boy.dir = 0
        self.boy.frame = 0
        self.boy.y = self.boy.base_y  # 또는 floor.top
        self.boy.is_grounded = True

    def exit(self, e=None):
        pass

    def do(self):
        # self.boy.frame = (self.boy.frame + win_frame_per_second * game_framework.frame_time) % 4
        self.boy.frame += win_frame_per_second * game_framework.frame_time

        # 마지막 프레임에서 멈추게 함
        if self.boy.frame >= 7:
            self.boy.frame = 6  # 마지막 프레임에서 고정

    def draw(self):
        cx = play_mode.camera_x
        cy = play_mode.camera_y
        s = play_mode.scale

        sx = int((self.boy.x - cx) * s)
        sy = int((self.boy.y - cy) * s)

        frame_int = int(self.boy.frame)
        if frame_int >= 7:
            frame_int = 6

        px = 90
        py = 80

        x, y, w, h = win_frame_data[frame_int]
        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(x, y, w, h, sx, sy-5, px*s, py*s)
        else:
            self.boy.image.clip_composite_draw(x, y, w, h, 0, 'h', sx, sy-5, px*s, py*s)

