from pico2d import load_image

class HPBar1:
    def __init__(self, char, x, y):
        self.char = char
        self.x = x
        self.y = y

        self.bar  = load_image('hp_frame.png')   # 테두리
        self.fill = load_image('hp_fill.png')    # 채워지는 바

        self.max_hp = 100
        self.max_width = 850   # 네가 잡아둔 값

    def update(self):
        pass

    def draw(self):
        # 1) HP 비율
        ratio = self.char.hp / self.max_hp
        if ratio < 0:
            ratio = 0

        bar_width = int(self.max_width * ratio)

        # 2) "풀피일 때" 기준으로 왼쪽 끝 좌표 계산
        full_left_x = (self.x + 140) - (self.max_width / 2.0)

        # 3) 현재 체력에서의 중심 = "왼쪽 끝 + 현재폭/2"
        cur_center_x = full_left_x + (bar_width / 2.0)

        # 5) 테두리는 네가 쓰던 위치 그대로
        self.bar.draw(self.x + 100, self.y, self.bar.w, self.bar.h)

        # 4) fill 그리기 (왼쪽 끝은 항상 full_left_x에 고정)
        self.fill.draw(
            cur_center_x,     # 바의 중심
            self.y + 2,
            bar_width,
            40
        )





class HPBar2:
    def __init__(self, char, x, y):
        self.char = char
        self.x = x
        self.y = y

        self.bar  = load_image('hp_frame.png')
        self.fill = load_image('hp_fill.png')

        self.max_hp = 100
        self.max_width = 850   # HPBar1과 맞추고 싶으면 850로

    def update(self):
        pass

    def draw(self):
        # HP 비율
        ratio = self.char.hp / self.max_hp
        if ratio < 0:
            ratio = 0

        bar_width = int(self.max_width * ratio)

        # ----- 🔥 오른쪽 고정용 기준(right_edge) 계산 -----
        # 풀피일 때 fill 중심이 어디에 있었는지부터 결정해야 하는데,
        # 이전 코드에서 HPBar2는 대략 self.x를 중심처럼 쓰고 있었으니까
        full_center_x = self.x - 140   # <- 여기 숫자는 네가 조절해서 맞추면 됨 (프레임에 맞춰)
        full_right_x  = full_center_x + (self.max_width / 2)

        # 현재 체력에서의 중심은 "오른쪽 - 현재폭/2"
        cur_center_x = full_right_x - (bar_width / 2)

        # 테두리 프레임은 네가 잡아둔 자리 그대로 (필요하면 -100 그대로 두고 조정)
        self.bar.clip_composite_draw(
            0, 0, self.bar.w, self.bar.h,
            0, 'h',
            self.x - 100,
            self.y
        )


        # fill은 좌우 반전해서 그림 (오른쪽에서 줄어드는 느낌)
        self.fill.clip_composite_draw(
            0, 0, self.fill.w, self.fill.h,
            0, 'h',
            cur_center_x,
            self.y + 2,
            bar_width,
            40
        )


