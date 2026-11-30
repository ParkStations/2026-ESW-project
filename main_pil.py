#import pi_io as io
import pc_io as io

import time
#from PIL import Image
from config import GUNS, FRAME_MS
from assets import HOME, INTERMISSION
from crosshair import control_crosshair, wobble, limit_position, update_radius, is_dash
from gun import can_fire, switch_gun, reload_gun
from combat import fire_shot, update_shots, update_enemies, enemy_attack
from draw import draw_all, apply_grayscale, update_fade
from stage import spawn_enemies, advance_phase, random_stage, calculate_reward, check_result

# 게임 상태
state = "home"
next_state = None

loading = False
load_timer = 1.0
fade_dir = 1

# 플레이어
max_hp = 100

# 입력
pressed = io.pressed
just_pressed = io.just_pressed
last = {"key": None, "time": 0}

# 인벤토리
inventory = [
    {"id": "Cattleman", "ammo": 0},
    {"id": "Ranger", "ammo": 0},
    {"id": "Schofield", "ammo": 0},
]
holding = 0
current_gun = inventory[holding]

# 탄착점
shots = []

# 스테이지 reset_stage() 실행용 값
stage, phase = 0, 0
current_stage = random_stage()
enemies = spawn_enemies(current_stage[phase], stage)

# 보상
player_record = {"money": 0, "fame": 0}
stage_record = {
    "bodyshot": 0,
    "headshot": 0,
    "disarmed": 0,
    "boss_kill_type": None
}

# 초기화
def reset_phase():
    global x, y, r
    global wobble_vx, wobble_vy, wobble_ay
    global phase, fire_cooldown, reload_timer
    global dash, moving, fired
    global camera_y

    # 조준점
    x, y, r = 120.0, 120.0, 15
    wobble_vx, wobble_vy, wobble_ay = 0, 0, 0.03

    # 총
    if phase == 0 or phase == 3:
        for gun in inventory:
            gun["ammo"] = GUNS[gun["id"]]["max_ammo"]
    fire_cooldown = 0
    reload_timer = 0
    fired = False

    # 이동 및 대시
    dash = False
    moving = False
    last.clear()
    last.update({"key": None, "time": 0})

    # 화면
    camera_y = 0
    shots.clear()

def reset_stage():
    global player_hp, reward_given

    # 체력 회복
    player_hp = max_hp

    # 스테이지 기록 및 보상
    stage_record.update({
        "bodyshot": 0,
        "headshot": 0,
        "disarmed": 0,
        "boss_kill_type": None
    })
    reward_given = False

# 시간
last_time = time.perf_counter()

def frame():
    global prev_stage, reward_given, camera_y, current_stage, next_state, img, fade_dir, loading, load_timer, reload_timer, holding, current_gun, moving, dash, x, y, wobble_vx, wobble_vy, wobble_ay, fire_cooldown, fired, shots, enemies, r, player_hp, state, stage, phase, last_time

    # 시간 계산
    now = time.perf_counter()
    dt = now - last_time
    last_time = now

    # 홈
    if state == "home":
        img = HOME

        if just_pressed and not loading:
            next_state = "playing"
            loading = True

    # 교전
    elif state == "playing":
        if enemies and not ("boss" in enemies[0]["name"]):
            camera_y = min(160, camera_y + 10) if "B" in pressed else max(0, camera_y - 10)

        is_in_cover = bool(camera_y == 160)

        # 전환 중
        if 0 < camera_y < 160:
            moving, dash, fired = False, False, False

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
            fire_pressed = bool("A" in just_pressed)
            fire_cooldown = max(0, fire_cooldown - dt)
            fired = can_fire(fire_pressed, fire_cooldown, current_gun["ammo"], is_in_cover)

            if fire_pressed and current_gun["ammo"] <= 0:
                print("딸깍")

            if fired:
                fire_cooldown = fire_shot(x, y, r, current_gun, enemies, shots, stage_record)

        # 교전 공통 부분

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
        state, loading = check_result(player_hp, enemies, phase, state, loading)

    # 클리어 (전투 화면 배경)
    elif state == "clear":
        if not reward_given:
            money, fame = calculate_reward(stage_record)

            player_record["money"] += money
            player_record["fame"] += fame
            print("돈",player_record["money"], " 명성", player_record["fame"] )

            reward_given = True

        if "A" in just_pressed:
            loading = True

    # 게임 오버
    elif state == "gameover":
        if "start" in just_pressed:
            io.close()
            return
    
    elif state == "intermission":
        img = INTERMISSION

        if "A" in just_pressed and not loading:
            next_state = "playing"
            loading = True

    # 로딩
    if loading:
        img, load_timer, fade_dir = update_fade(img, load_timer, fade_dir, dt)

        # 페이드아웃 완료
        if load_timer == 0.0:
            prev_stage = stage

            if state in ("playing", "clear"):
                stage, phase, enemies, current_stage, next_state = advance_phase(
                    stage, phase, current_stage
                )

                reset_phase()

                if stage != prev_stage:
                    reset_stage()

            state = next_state

        # 페이드인 완료
        elif load_timer == 1.0:
            loading = False

    # 화면 출력
    io.show(img)

    # 이번 프레임에 눌린 목록 초기화
    just_pressed.clear()

    # 다음 프레임 예약
    io.after(FRAME_MS, frame)

# 게임 실행
reset_phase()
reset_stage()

frame()
io.run()