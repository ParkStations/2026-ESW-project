import pi_io as io
#import pc_io as io
import time

from config import GUNS, FRAME_MS, SHOP_ITEMS
from assets import BACKGROUNDS
from crosshair import control_crosshair, wobble, limit_position, update_radius, is_dash
from gun import can_fire, switch_gun, reload_gun
from combat import fire_shot, update_shots, update_enemies, enemy_attack
from draw import draw_field, draw_ui, draw_gameover, draw_clear, draw_intermission, apply_grayscale, update_fade
from stage import spawn_enemies, advance_phase, random_stage, check_result
from reward import update_record, get_fame_rank
from shop import random_shop, get_shop_price, buy_item, upgrade

# 게임 상태
state = "title"
next_state = None

loading = False
load_timer = 1.0
fade_dir = 1

# 입력
pressed = io.pressed
just_pressed = io.just_pressed
last = {}

# 탄착점
shots = []

# 기록
player_record = {}
stage_record = {}

# 초기화
def reset_phase():
    global x, y, r
    global wobble_vx, wobble_vy, wobble_ay
    global fire_cooldown, reload_timer, fired
    global dash, moving
    global camera_y, hit_timer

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
    hit_timer = 0
    shots.clear()


def reset_stage():
    global player_hp, reward_given, shop_item

    # 체력 회복
    player_hp = max_hp

    # 스테이지 기록 및 보상
    stage_record.update({
        "bodyshot": 0,
        "headshot": 0,
        "disarmed": 0,
        "boss_kill_type": None,

        "total_shots": 0,
        "hit_shots": 0
    })
    reward_given = False

    # 상점 초기화
    shop_item = None


def reset_game():
    global max_hp, rank
    global inventory, holding, current_gun
    global stage, phase, current_stage, enemies

    # 플레이어
    max_hp = 100
    rank = "Unknown"

    # 플레이어 누적 기록
    player_record.update({
        "money": 0,
        "fame": 0,

        "total_bounty": 0,
        "kills": 0,
        "captures": 0,

        "total_shots": 0,
        "hit_shots": 0
    })

    # 상점
    for item in SHOP_ITEMS.values():
        if "purchased" in item:
            item["purchased"] = 0

    # 인벤토리
    inventory = [
        {"id": "Cattleman", "ammo": 0, "upgrade": 0},
#        {"id": "Ranger", "ammo": 0, "upgrade": 0},
#        {"id": "Schofield", "ammo": 0, "upgrade": 0}
    ]
    holding = 0
    current_gun = inventory[holding]

    # 스테이지
    stage, phase = 0, 0
    current_stage = random_stage()
    enemies = spawn_enemies(current_stage[phase], stage)

    # 하위 초기화
    reset_stage()
    reset_phase()


def frame():
    global last_time

    global state, next_state, loading, load_timer, fade_dir, img
    global stage, phase, current_stage, enemies
    global max_hp, player_hp, hit_timer, rank, reward_given
    global shop_item, shop_price, discounted

    global x, y, r, wobble_vx, wobble_vy, wobble_ay, camera_y
    global moving, dash

    global holding, current_gun, fire_cooldown, reload_timer, fired, shots

    # 시간 계산
    now = time.perf_counter()
    dt = now - last_time
    last_time = now

    # 홈
    if state == "title":
        img = BACKGROUNDS[state]

        if just_pressed and not loading:
            next_state = "playing"
            loading = True

    # 플레이
    elif state == "playing":
        is_boss = bool(enemies and "boss" in enemies[0]["name"])
        fire_cooldown = max(0, fire_cooldown - dt)


        if not is_boss:
            camera_y = min(160, camera_y + 800 * dt) if "B" in pressed else max(0, camera_y - 800 * dt)

        is_in_cover = bool(camera_y == 160)

        # 결투 중 총 교체
        if is_boss and "B" in pressed:
            moving, dash, fired = False, False, False

            holding, reload_timer = switch_gun(holding, len(inventory), just_pressed, reload_timer)
            current_gun = inventory[holding]

        # 전환 중
        elif 0 < camera_y < 160:
            moving, dash, fired = False, False, False
            reload_timer = 0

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

            x, y = control_crosshair(dash, dt, pressed, x, y)
            x, y, wobble_vx, wobble_vy, wobble_ay = wobble(x, y, wobble_vx, wobble_vy, wobble_ay)
            x, y = limit_position(x, y)

            # 발사 처리
            fire_pressed = bool("A" in just_pressed)
            fired = can_fire(fire_pressed, fire_cooldown, current_gun["ammo"], is_in_cover)

            if fire_pressed and current_gun["ammo"] <= 0:
                print("딸깍")

            if fired:
                fire_cooldown = fire_shot(x, y, r, current_gun, enemies, shots, stage_record)

        # 탄착점 및 적 리스트 갱신
        shots = update_shots(shots, dt)
        enemies = update_enemies(enemies, dt)

        # 적 공격
        player_hp, damaged = enemy_attack(enemies, is_in_cover, dt, player_hp)
        if damaged:
            hit_timer = 0.15
        else:
            hit_timer = max(0.0, hit_timer - dt)

        # 반지름 변화
        r = update_radius(r, is_in_cover, fired, moving, dash, dt, current_gun)

        # 승패 판정
        state, loading = check_result(player_hp, enemies, phase, state, loading)

        # 화면 생성
        img = draw_field(enemies, shots, camera_y)
        img = draw_ui(img, x, y, r, (player_hp/max_hp), current_gun, hit_timer, camera_y)
        img = draw_gameover(img, player_record, rank, stage) if state == "gameover" else img

    # 클리어
    elif state == "clear":
        if not reward_given:
            money, fame = update_record(player_record, stage_record)
            rank = get_fame_rank(player_record["fame"])
            reward_given = True

            img = draw_clear(img, player_record, money, fame, rank)

            print("돈",player_record["money"], " 명성", player_record["fame"] )

        if "A" in just_pressed:
            loading = True

    # 게임 오버
    elif state == "gameover":
        if "start" in just_pressed and not loading:
            io.close()
            return

        elif "B" in just_pressed and not loading:
            next_state = "title"
            loading = True

        elif "A" in just_pressed and not loading:
            phase = 0
            enemies = spawn_enemies(current_stage[phase], stage)

            reset_stage()
            reset_phase()

            next_state = "playing"
            loading = True

    # 상점
    elif state == "intermission":
        if not shop_item:
            shop_item = random_shop(inventory)
            shop_price, discounted = get_shop_price(shop_item, rank)

        if "B" in just_pressed and not loading:
            next_state = "playing"
            loading = True

        elif "A" in just_pressed and not loading:
            if buy_item(shop_item, discounted, player_record, inventory):
                max_hp = upgrade(shop_item, inventory, max_hp)
                player_hp = max_hp
                print("구매 성공")

                next_state = "playing"
                loading = True
            else:
                print("구매 실패")
        
        img = draw_intermission(
            shop_item,
            shop_price,
            discounted,
            player_record["money"]
        )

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

            elif state == "gameover" and next_state == "title":
                reset_game()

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
reset_game()

last_time = time.perf_counter()

frame()
io.run()