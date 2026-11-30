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
PART_MULT = {"head": 100, "arm": 100, "body": 1}

GUNS = {
    "Schofield": {            # S&W M3
        "name": "Schofield",
        "damage": 3,          # 위력
        "max_ammo": 6,        # 장탄수
        "bloom": 5,           # 반동 (반지름 증가량)
        "recovery": 0.9,      # 회복 (반지름 감소량)
        "fire_interval": 0.3, # 발사 간격(초)
        "reload_time": 1.5,   # 장전 시간(초)
    },
    "Cattleman": {            # Colt Single Action Army
        "name": "Cattleman",
        "damage": 4,
        "max_ammo": 6,
        "bloom": 6,
        "recovery": 0.6,
        "fire_interval": 0.5,
        "reload_time": 0.4,
    },
    "Ranger": {               # Colt Walker
        "name": "Ranger",
        "damage": 7,
        "max_ammo": 6,
        "bloom": 10,
        "recovery": 0.5,
        "fire_interval": 0.8,
        "reload_time": 0.9,
    },
}

# 적 종류
MOB_TYPES = {
    "outlaw": {                                # 느린 공속, 높은 공격력
#        "image": "enemy_normal",
        "zones": {
            "head": (0.38, 0.63, 0.08, 0.19),  # (왼, 오른, 위, 아래)
            "arm": (0.02, 0.23, 0.21, 0.58)
        },
        "hp": 1,
        "attack_interval": 3.0,
        "attack_damage": 4,
        "attack_accuracy": 0.4,
    },
    "bandido": {                               # 밸런스
#        "image": "enemy_normal",
        "zones": {
            "head": (0.38, 0.60, 0.07, 0.16),
            "arm": (0.03, 0.24, 0.19, 0.55)
        },
        "hp": 1,
        "attack_interval": 2.0,
        "attack_damage": 2,
        "attack_accuracy": 0.5,
    },
    "brave": {                                 # 빠른 공속, 낮은 공격력
#        "image": "enemy_normal",
        "zones": {
            "head": (0.40, 0.62, 0.06, 0.15),
            "arm": (0.03, 0.24, 0.19, 0.55)
        },
        "hp": 1,
        "attack_interval": 1.0,
        "attack_damage": 1,
        "attack_accuracy": 0.6,
    },
    "outlaw_boss": {                                # 느린 공속, 높은 공격력
#        "image": "enemy_normal",
        "zones": {
            "head": (0.38, 0.63, 0.08, 0.19),  # (왼, 오른, 위, 아래)
            "arm": (0.02, 0.23, 0.21, 0.58)
        },
        "hp": 5,
        "attack_interval": 3.0,
        "attack_damage": 4,
        "attack_accuracy": 0.4,
    },
    "bandido_boss": {                                # 느린 공속, 높은 공격력
#        "image": "enemy_normal",
        "zones": {
            "head": (0.38, 0.63, 0.08, 0.19),  # (왼, 오른, 위, 아래)
            "arm": (0.02, 0.23, 0.21, 0.58)
        },
        "hp": 5,
        "attack_interval": 3.0,
        "attack_damage": 4,
        "attack_accuracy": 0.4,
    },
    "brave_boss": {                                # 느린 공속, 높은 공격력
#        "image": "enemy_normal",
        "zones": {
            "head": (0.38, 0.63, 0.08, 0.19),  # (왼, 오른, 위, 아래)
            "arm": (0.02, 0.23, 0.21, 0.58)
        },
        "hp": 5,
        "attack_interval": 3.0,
        "attack_damage": 4,
        "attack_accuracy": 0.4,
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