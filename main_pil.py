import pi_io as io
#import pc_io as io

<<<<<<< Updated upstream
from pc_io import pressed, just_pressed
=======

import time
from io import pressed, just_pressed
>>>>>>> Stashed changes
from PIL import Image
from config import GUNS, STAGES, WIDTH, HEIGHT
from crosshair import control_crosshair, wobble, limit_position, update_radius, is_dash
from gun import can_fire, switch_gun, reload_gun
from combat import fire_shot, update_shots, enemy_attack
from draw import draw_all
from stage import spawn_enemies, advance_phase

# 고정 값
FRAME_MS = 16                                                         # 약 60fps

# 이미지 불러오기
background = Image.open('./assets/images/sunset.png').convert("RGBA")
background = background.resize((WIDTH, HEIGHT))

PLAYER_IDLE = Image.open('./assets/images/player_idle.png').convert("RGBA")
PLAYER_IDLE = PLAYER_IDLE.resize((288, 384), Image.LANCZOS)

ENEMY = Image.open('./assets/images/enemy_normal_idle.png').convert("RGBA")
ENEMY = ENEMY.resize((120, 180), Image.LANCZOS)

IMAGES = {"enemy_normal": ENEMY}                # MOB_TYPES의 "image" 이름과 연결

# 게임 상태 (바뀌는 값)
state = "playing"                               # playing / gameover / clear
player_hp = 100

# 조준점
x, y = 120.0, 120.0
r = 15
wobble_vx, wobble_vy, wobble_ay = 0, 0, 0.03
moving = False
dash = False
last = {"key": None, "time": 0}                 # 대시 더블탭 기록

# 총
inventory = [
    {"id": "Cattleman", "ammo": GUNS["Cattleman"]["max_ammo"]},
    {"id": "Ranger", "ammo": GUNS["Ranger"]["max_ammo"]},
    {"id": "Schofield", "ammo": GUNS["Schofield"]["max_ammo"]},
]
holding = 0
current_gun = inventory[holding]
fire_cooldown = 0
reload_timer = 0
fired = False
shots = []

# 적 / 스테이지
stage = 0
phase = 0
enemies = spawn_enemies(STAGES[stage][phase], IMAGES)

# 시간
last_time = time.perf_counter()

def frame():
    global reload_timer, holding, current_gun, moving, dash, x, y, wobble_vx, wobble_vy, wobble_ay, fire_cooldown, fired, shots, enemies, r, player_hp, state, stage, phase, last_time

    # 시간
    now = time.perf_counter()
    dt = now - last_time
    last_time = now

    if state == "playing":
        is_in_cover = "B" in pressed

        if is_in_cover:
            holding, reload_timer = switch_gun(holding, len(inventory), just_pressed, reload_timer)
            current_gun = inventory[holding]
            reload_timer = reload_gun(current_gun, reload_timer, dt)
        else:
            # 조준점 이동 및 흔들림
            moving = bool({"up", "left", "down", "right"} & pressed)
            dash = is_dash(moving, dash, just_pressed, now, last)

            x, y = control_crosshair(dash, pressed, x, y)
            x, y, wobble_vx, wobble_vy, wobble_ay = wobble(x, y, wobble_vx, wobble_vy, wobble_ay)
            x, y = limit_position(x, y)

            # 발사 처리
            fire_pressed = "A" in just_pressed
            fire_cooldown = max(0, fire_cooldown - dt)
            fired = can_fire(fire_pressed, fire_cooldown, current_gun["ammo"], is_in_cover)

<<<<<<< Updated upstream
            if fired:
                fire_cooldown = fire_shot(x, y, r, current_gun, enemies, shots)

            if fire_pressed and current_gun["ammo"] <= 0:
                print("딸깍")
=======
            if fire_pressed and current_gun["ammo"] <= 0:
                print("딸깍")

            if fired:
                fire_cooldown = fire_shot(x, y, r, current_gun, enemies, shots)
>>>>>>> Stashed changes

            # 탄착점 및 적 리스트 갱신
            shots = update_shots(shots)
            enemies = [e for e in enemies if e["hp"] > 0]

            # 적 공격 (엄폐 중에도 계속)
            player_hp = enemy_attack(enemies, player_hp, dt)

        # 반지름 변화
        r = update_radius(r, is_in_cover, current_gun, fired, moving, dash)

        # 이번 프레임에 눌린 목록 초기화
        just_pressed.clear()

        # 승패 판정
        if player_hp <= 0:
            state = "gameover"
            print(state)

        elif len(enemies) == 0:
            stage, phase, enemies, state = advance_phase(stage, phase, IMAGES)

    elif state in ("gameover", "clear"):
        if "start" in just_pressed:
            io.close()
            return

    # 화면 생성 및 출력 (배경 → 적 → 조준점 → 탄착점)
    img = draw_all(background, PLAYER_IDLE, enemies, x, y, r, shots)
<<<<<<< Updated upstream
    pc_io.show(img)
=======
    img = apply_grayscale(img, player_hp, 30)

    io.show(img)
>>>>>>> Stashed changes

    # 다음 프레임 예약
    io.after(FRAME_MS, frame)

frame()
io.run()