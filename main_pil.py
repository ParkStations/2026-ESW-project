import time
import tkinter as tk

from config import GUNS, STAGES
from input_handler import is_dash
from crosshair import control_crosshair, wobble, limit_position, update_radius
from gun import can_fire, switch_gun, reload_gun
from combat import fire_shot, update_shots, enemy_attack
from draw import draw_all
from stage import spawn_enemies

WIDTH, HEIGHT = 240, 240
SCALE = 2                                    # PC 환경에서 확대
FRAME_MS = 16                                # 약 60fps

root = tk.Tk()
root.title("WANTED")

background = Image.open('./assets/images/sunset.png').convert("RGBA")
background = background.resize((WIDTH, HEIGHT))

PLAYER_IDLE = Image.open('./assets/images/player_idle.png').convert("RGBA")
PLAYER_IDLE = PLAYER_IDLE.resize((288, 384), Image.LANCZOS)

ENEMY = Image.open('./assets/images/enemy_normal_idle.png').convert("RGBA")
ENEMY = ENEMY.resize((120, 180), Image.LANCZOS)

IMAGES = {"enemy_normal": ENEMY}

label = tk.Label(root)
label.pack()

# 입력 상태
pressed = set()                              # 지금 눌려 있는 키
just_pressed = set()                         # 이번 프레임에 새로 눌린 키

def on_key_press(event):
    key = event.keysym.lower()
    if key not in pressed:                   # 키 반복(auto-repeat) 무시
        just_pressed.add(key)
    pressed.add(key)

def on_key_release(event):
    pressed.discard(event.keysym.lower())

root.bind("<KeyPress>", on_key_press)
root.bind("<KeyRelease>", on_key_release)

last = {"key": None, "time": 0}
moving = False
dash = False

# 상태
x, y = 120.0, 120.0
r = 15
# wobble_vx, wobble_vy, wobble_ay = 0, 0, 0.01
wobble_vx, wobble_vy, wobble_ay = 0, 0, 0.03

player_hp = 10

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

stage = 0
phase = 0
enemies = spawn_enemies(STAGES[stage][phase], IMAGES)
state = "playing"

last_time = time.perf_counter()

def frame():
    global reload_timer, holding, current_gun, moving, dash, x, y, wobble_vx, wobble_vy, wobble_ay, fire_cooldown, fired, shots, enemies, r, player_hp, state, stage, phase, last_time

    # 시간
    now = time.perf_counter()
    dt = now - last_time
    last_time = now

    if state == "playing":
        is_in_cover = "m" in pressed

        if is_in_cover:
            holding, reload_timer = switch_gun(holding, len(inventory), just_pressed, reload_timer)
            current_gun = inventory[holding]
            reload_timer = reload_gun(current_gun, reload_timer, dt)
        else:
            # 조준점 이동 및 흔들림
            moving = bool({"w", "a", "s", "d"} & pressed)
            dash = is_dash(moving, dash, just_pressed, now, last)

            x, y = control_crosshair(dash, pressed, x, y)
            x, y, wobble_vx, wobble_vy, wobble_ay = wobble(x, y, wobble_vx, wobble_vy, wobble_ay)
            x, y = limit_position(x, y)

            # 발사 처리
            fire_pressed = "k" in just_pressed
            fire_cooldown = max(0, fire_cooldown - dt)
            fired = can_fire(fire_pressed, fire_cooldown, current_gun["ammo"], is_in_cover)

            if fired:
                fire_cooldown = fire_shot(x, y, r, current_gun, enemies, shots)

            if fire_pressed and current_gun["ammo"] <= 0:
                print("딸깍")

            # 반지름 변화
#            r = update_radius(r, current_gun, fired, moving, dash)

            # 탄착점 및 적 리스트 갱신
            shots = update_shots(shots)
            enemies = [e for e in enemies if e["hp"] > 0]

            # 적 공격 (엄폐 중에도 계속)
            player_hp = enemy_attack(enemies, player_hp, dt)

        # 반지름 변화
        r = update_radius(r, is_in_cover, current_gun, fired, moving, dash)

        # 승패 판정
        if player_hp <= 0:
            state = "gameover"
            print(state)

        elif len(enemies) == 0:
            if phase < len(STAGES[stage]) - 1:                        # 다음 페이즈 O?
                phase += 1
                enemies = spawn_enemies(STAGES[stage][phase], IMAGES)
                print("phase", phase + 1)
            elif stage < len(STAGES) - 1:                             # 다음 스테이지 O?
                stage += 1
                phase = 0
                enemies = spawn_enemies(STAGES[stage][phase], IMAGES)
                print("stage", stage + 1)
            else:                                                     # 게임 클리어
                state = "clear"
                print(state)

    elif state in ("gameover", "clear"):
        if "return" in just_pressed:
            root.destroy()
            return

    # 화면 생성 (배경 → 적 → 조준점 → 탄착점)
    img = draw_all(background, PLAYER_IDLE, enemies, x, y, r, shots)

    img = img.resize((WIDTH * SCALE, HEIGHT * SCALE), Image.NEAREST)  # img 크기 재설정
    photo = ImageTk.PhotoImage(img)                                   # Tk 호환 이미지(photo)로 변환

    label.configure(image=photo)                                      # 화면 출력
    label.image = photo                                               # 참조 유지(없으면 이미지가 사라짐)

    just_pressed.clear()                                              # 이번 프레임 처리가 끝났으니 비움
    root.after(FRAME_MS, frame)                                       # 다음 프레임 예약

frame()
root.mainloop()