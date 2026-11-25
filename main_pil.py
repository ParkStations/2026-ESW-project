import time
import tkinter as tk

from PIL import Image, ImageDraw, ImageTk
from config import STAGES
# input
from crosshair import control_crosshair, wobble, limit_position, update_radius
# gun
from combat import pick_shot_point, update_shots
# draw
from stage import spawn_enemies

WIDTH, HEIGHT = 240, 240
SCALE = 2                                    # PC 환경에서 확대
FRAME_MS = 16                                # 약 60fps

root = tk.Tk()
root.title("WANTED")

background = Image.open('./assets/images/sunset.png').convert("RGBA")
background = background.resize((WIDTH, HEIGHT))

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

# 상태
x, y = 120.0, 120.0
r = 15
wobble_vx, wobble_vy, wobble_ay = 0, 0, 0.01

current_gun = {"id": "Cattleman", "ammo": 6} # 임시: 발사를 붙이기 전까지 자리만 채움
shots = []

ENEMY = Image.open('./assets/images/enemy_normal_idle.png').convert("RGBA")
ENEMY = ENEMY.resize((120, 180), Image.LANCZOS)

IMAGES = {"enemy_normal": ENEMY}    

stage = 0
phase = 0
enemies = spawn_enemies(STAGES[stage][phase], IMAGES)

last_time = time.perf_counter()

def frame():
    global x, y, wobble_vx, wobble_vy, wobble_ay, r, shots, last_time

    # 시간
    now = time.perf_counter()
    dt = now - last_time
    last_time = now

    # 조준점 이동 및 흔들림
    x, y = control_crosshair(False, pressed, x, y)
    x, y, wobble_vx, wobble_vy, wobble_ay = wobble(x, y, wobble_vx, wobble_vy, wobble_ay)
    x, y = limit_position(x, y)

    # 발사 처리
    fired = "k" in just_pressed

    if fired:
        hit_x, hit_y = pick_shot_point(x, y, r)
        shots.append([hit_x, hit_y, 30])

    # 반지름 변화
    moving = bool({"w", "a", "s", "d"} & pressed)
    r = update_radius(r, current_gun, fired, moving, False)

    # 화면 생성 (배경 → 적 → 조준점 → 탄착점)
    img = background.copy()                  # 배경 이미지 복사
    for enemy in enemies:                    # 적 이미지 붙이기 (img 위)
        img.paste(
            enemy["image"],
            (enemy["x"], enemy["y"]),
            enemy["image"]
        )
    
    draw = ImageDraw.Draw(img)               # 그리기 도구 draw (img 위)
    draw.ellipse(                            # 조준점 그리기 (img 위)
        (x - r, y - r, x + r, y + r),
        outline=(50, 255, 50),
        width=2
    )
    for sx, sy, _ in shots:                  # 탄착점 그리기 (img 위)
        draw.ellipse(
            (sx - 2, sy - 2, sx + 2, sy + 2), 
            fill=(50, 255, 50)
        )

    img = img.resize((WIDTH * SCALE, HEIGHT * SCALE), Image.NEAREST) # img 크기 재설정
    photo = ImageTk.PhotoImage(img)                                  # Tk 호환 이미지(photo)로 변환
    label.configure(image=photo)                                       # 화면 출력
    label.image = photo                                                # 참조 유지(없으면 이미지가 사라짐)

    shots = update_shots(shots)              # 탄착점 리스트 갱신
    just_pressed.clear()                     # 이번 프레임 처리가 끝났으니 비움
    root.after(FRAME_MS, frame)              # 다음 프레임 예약

frame()
root.mainloop()