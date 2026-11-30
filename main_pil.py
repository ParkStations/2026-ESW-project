#import pi_io as io
import pc_io as io

import time
#from PIL import Image
from config import GUNS, STAGES, FRAME_MS
from assets import HOME, INTERMISSION
from crosshair import control_crosshair, wobble, limit_position, update_radius, is_dash
from gun import can_fire, switch_gun, reload_gun
from combat import fire_shot, update_shots, update_enemies, enemy_attack
from draw import draw_all, apply_grayscale, fade
from stage import spawn_enemies, advance_phase, random_stage

# IMAGES = {"enemy_normal": ENEMY}                # MOB_TYPES의 "image" 이름과 연결

# 게임 상태 (바뀌는 값)
state = "home"                                    # home / playing / gameover / clear
next_state = None
max_hp = 100
player_hp = 100
loading = False
load_timer = 1.0
fade_dir = 1

# 조준점
x, y = 120.0, 120.0
r = 15
wobble_vx, wobble_vy, wobble_ay = 0, 0, 0.03
camera_y = 0

pressed = io.pressed
just_pressed = io.just_pressed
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
current_stage = random_stage()
enemies = spawn_enemies(current_stage[phase], stage)

# 시간
last_time = time.perf_counter()

def frame():
    global camera_y, current_stage, next_state, img, fade_dir, loading, load_timer, reload_timer, holding, current_gun, moving, dash, x, y, wobble_vx, wobble_vy, wobble_ay, fire_cooldown, fired, shots, enemies, r, player_hp, state, stage, phase, last_time

    # 시간
    now = time.perf_counter()
    dt = now - last_time
    last_time = now

    if state == "home":
        img = HOME

        if "A" in pressed:
            next_state = "playing"
            loading = True

    elif state == "playing":
        is_in_cover = camera_y == 160
        if enemies and not ("boss" in enemies[0]["name"]):
            camera_y = min(160, camera_y + 10) if "B" in pressed else max(0, camera_y - 10)

        # 전환 중
        if 0 < camera_y < 160:
            moving = False
            dash = False
            fired = False
            pass
        # 은폐 중
        elif is_in_cover:
            holding, reload_timer = switch_gun(holding, len(inventory), just_pressed, reload_timer)
            current_gun = inventory[holding]
            reload_timer = reload_gun(current_gun, reload_timer, dt)
        # 교전 중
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

            if fire_pressed and current_gun["ammo"] <= 0:
                print("딸깍")

            if fired:
                fire_cooldown = fire_shot(x, y, r, current_gun, enemies, shots)

        # 탄착점 및 적 리스트 갱신
        shots = update_shots(shots)
        enemies = update_enemies(enemies, dt)

        # 적 공격 (엄폐 중에도 계속)
        player_hp = enemy_attack(enemies, player_hp, dt, is_in_cover)

        # 반지름 변화
        r = update_radius(r, is_in_cover, current_gun, fired, moving, dash)

        # 화면 생성 (배경 → 적 → 조준점 → 탄착점)
        img = draw_all(enemies, x, y, r, shots, current_gun, camera_y)
        img = apply_grayscale(img, player_hp, max_hp)

        # 승패 판정
        if player_hp <= 0:
            state = "gameover"
            print(state)

        elif all(enemy["state"] != "idle" for enemy in enemies):
            loading = True
            if load_timer == 0.0:
                stage, phase, enemies, current_stage, next_state = advance_phase(stage, phase, current_stage)


    elif state in ("gameover", "clear"):
        if "start" in just_pressed:
            io.close()
            return
    
    elif state == "intermission":
        img = INTERMISSION

        if "A" in pressed:
            next_state = "playing"
            loading = True

    # 이번 프레임에 눌린 목록 초기화
    just_pressed.clear()

    # 로딩 화면
    if loading:
        if load_timer == 0.0:               # -> state
            fade_dir = +1
        elif load_timer == 1.0:             # state ->
            fade_dir = -1

        load_timer += dt * fade_dir
        load_timer = max(0.0, min(1.0, load_timer))
        print(load_timer)

        if load_timer >= 1.0:               # -> state
            load_timer = 1.0
            loading = False
        elif load_timer <= 0:               # state ->
            load_timer = 0.0
#            if state == "playing":
#                stage, phase, enemies, current_stage, next_state = advance_phase(
#                    stage, phase, current_stage
#                )
            state = next_state

        img = fade(img, load_timer)

    # 화면 출력
    io.show(img)

    # 다음 프레임 예약
    io.after(FRAME_MS, frame)

frame()
io.run()