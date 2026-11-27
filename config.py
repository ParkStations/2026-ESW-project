from PIL import Image

# 화면
WIDTH = 240
HEIGHT = 240
FRAME_MS = 16 

# 색상
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 50, 50)
GREEN = (50, 255, 50)

# 조준점
RADIUS_MIN = 3
RADIUS_MAX = 25

# 입력
DOUBLE_TAP_TIME = 0.25

# 전투
PART_MULT = {"head": 100, "body": 1, "hat": 0}

GUNS = {
    "Schofield": {            # S&W M3
        "name": "Schofield",
        "damage": 3,          # 위력
        "max_ammo": 6,        # 장탄수
        "bloom": 5,           # 반동 (반지름 증가량)
        "fire_interval": 0.3, # 발사 간격(초)
        "reload_time": 1.5,   # 장전 시간(초)
    },
    "Cattleman": {            # Colt Single Action Army
        "name": "Cattleman",
        "damage": 4,
        "max_ammo": 6,
        "bloom": 6,
        "fire_interval": 0.5,
        "reload_time": 0.4,
    },
    "Ranger": {               # Colt Walker
        "name": "Ranger",
        "damage": 7,
        "max_ammo": 6,
        "bloom": 10,
        "fire_interval": 0.8,
        "reload_time": 0.9,
    },
}

# 적 종류
MOB_TYPES = {
    "weak": {
#        "image": "enemy_normal",
        "zones": {"head": (0.38, 0.63, 0.11, 0.23)},   # (왼, 오른, 위, 아래)
        "hp": 1,
        "attack_interval": 3.0,
        "attack_damage": 1,
        "attack_accuracy": 0.4,
    },
    "mid": {
#        "image": "enemy_normal",
        "zones": {"head": (0.38, 0.63, 0.11, 0.23)},
        "hp": 5,
        "attack_interval": 2.0,
        "attack_damage": 1,
        "attack_accuracy": 0.5,
    },
    "strong": {
#        "image": "enemy_normal",
        "zones": {"head": (0.38, 0.63, 0.11, 0.23)},
        "hp": 7,
        "attack_interval": 1.0,
        "attack_damage": 1,
        "attack_accuracy": 0.6,
    },
}

# 스테이지 표
STAGES = [
    [
        # stage 1
        {"mobs": ("weak", 1), "positions": [(60, 50)], "first_attack_delay": 3.0},                      # phase 1
        {"mobs": ("weak", 2), "positions": [(10, 50), (110, 50)], "first_attack_delay": 2.5},           # phase 2
        {"mobs": ("weak", 3), "positions": [(10, 50), (60, 50), (110, 50)], "first_attack_delay": 2.0}, # phase 3
        {"mobs": ("strong", 1), "positions": [(60, 50)], "first_attack_delay": 10.0}                    # boss
    ],
    [
        # stage 2
        {"mobs": ("weak", 1), "positions": [(60, 50)], "first_attack_delay": 3.0},                      # phase 1
        {"mobs": ("weak", 2), "positions": [(10, 50), (110, 50)], "first_attack_delay": 2.5},           # phase 2
        {"mobs": ("weak", 3), "positions": [(10, 50), (60, 50), (110, 50)], "first_attack_delay": 2.0}, # phase 3
        {"mobs": ("strong", 1), "positions": [(60, 50)], "first_attack_delay": 10.0}                    # boss
    ],
    [
        # stage 3
        {"mobs": ("weak", 1), "positions": [(60, 50)], "first_attack_delay": 3.0},                      # phase 1
        {"mobs": ("weak", 2), "positions": [(10, 50), (110, 50)], "first_attack_delay": 2.5},           # phase 2
        {"mobs": ("weak", 3), "positions": [(10, 50), (60, 50), (110, 50)], "first_attack_delay": 2.0}, # phase 3
        {"mobs": ("strong", 1), "positions": [(60, 50)], "first_attack_delay": 10.0}                    # boss
    ]
]

# 이미지 불러오기
HOME = Image.open('./assets/images/home.png').convert("RGBA")
HOME = HOME.resize((WIDTH, HEIGHT))

background = Image.open('./assets/images/sunset.png').convert("RGBA")
background = background.resize((WIDTH, HEIGHT))

PLAYER_IDLE = Image.open('./assets/images/player_idle.png').convert("RGBA")
PLAYER_IDLE = PLAYER_IDLE.resize((288, 384), Image.LANCZOS)

ENEMY = {}
for name in ("weak", "mid", "strong"):
    ENEMY[name] = Image.open('./assets/images/enemy_normal_idle.png').convert("RGBA")
    ENEMY[name] = ENEMY[name].resize((120, 180), Image.LANCZOS)

CYLINDERS = {}
for n in range(7):
    CYLINDERS[n] = Image.open(f'./assets/images/Cylinder_{n}.png').convert("RGBA")
    CYLINDERS[n] = CYLINDERS[n].resize((40, 40), Image.LANCZOS)