# 화면
WIDTH = 240
HEIGHT = 240
FRAME_MS = 16

# 색상
RED = (255, 50, 50)
GREEN = (50, 255, 50)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)

# 조준점
RADIUS_MIN = 2
RADIUS_MAX = 25

# 입력
DOUBLE_TAP_TIME = 0.25

# 전투
PART_MULT = {"head": 100, "arm": 2, "body": 1}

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

HP_RANKS = [
    (0.7, GREEN),
    (0.3, YELLOW),
    (0.0, RED)
]

# 적 종류
MOB_TYPES = {
    "outlaw": {                                # 느린 공속, 높은 공격력
        "zones": {
            "head": (0.38, 0.63, 0.08, 0.19),  # (왼, 오른, 위, 아래)
            "arm": (0.02, 0.23, 0.21, 0.58)
        },
        "hp": 2,
        "attack_interval": 3.0,
        "attack_damage": 4,
        "attack_accuracy": 0.4,
    },
    "bandido": {                               # 밸런스
        "zones": {
            "head": (0.38, 0.60, 0.07, 0.16),
            "arm": (0.03, 0.24, 0.19, 0.55)
        },
        "hp": 2,
        "attack_interval": 2.0,
        "attack_damage": 2,
        "attack_accuracy": 0.5,
    },
    "brave": {                                 # 빠른 공속, 낮은 공격력
        "zones": {
            "head": (0.40, 0.62, 0.06, 0.15),
            "arm": (0.03, 0.24, 0.19, 0.55)
        },
        "hp": 1,
        "attack_interval": 1.0,
        "attack_damage": 1,
        "attack_accuracy": 0.6,
    },
        "outlaw_boss": {                           # 느린 공속, 높은 공격력
            "zones": {
                "head": (0.43, 0.65, 0.11, 0.20),  # (왼, 오른, 위, 아래)
                "arm": (0.02, 0.27, 0.19, 0.55)
            },
            "hp": 7,
            "attack_interval": 1.1,
            "attack_damage": 29,
            "attack_accuracy": 0.7,
        },
        "bandido_boss": {                          # 밸런스
            "zones": {
                "head": (0.43, 0.64, 0.07, 0.16),  # (왼, 오른, 위, 아래)
                "arm": (0.01, 0.27, 0.16, 0.49)
            },
            "hp": 6,
            "attack_interval": 1.0,
            "attack_damage": 22,
            "attack_accuracy": 0.8,
        },
        "brave_boss": {                            # 빠른 공속, 낮은 공격력
            "zones": {
                "head": (0.40, 0.59, 0.12, 0.20),  # (왼, 오른, 위, 아래)
                "arm": (0.02, 0.27, 0.20, 0.50)
            },
            "hp": 5,
            "attack_interval": 0.7,
            "attack_damage": 12,
            "attack_accuracy": 1.0,
        },
    }

# 현상금 배율
BOUNTY_MULT = {
    "bodyshot": 1.0,
    "headshot": 1.0,
    "disarmed": 1.5
}

# 명성 보상 및 등급
FAME_REWARDS = {
    "normal": {
        "bodyshot": 1,
        "headshot": 2,
        "disarmed": 3
    },
    "boss": {
        "bodyshot": 2,
        "headshot": 4,
        "disarmed": 6
    }
}
FAME_RANKS = [
    (600, "Legend"),
    (420, "Gunslinger"),
    (270, "Hired Gun"),
    (150, "Cowboy"),
    (60, "Greenhorn"),
    (0, "Unknown")
]
FAME_DISCOUNTS = {
    "Unknown": 0.00,
    "Greenhorn": 0.02,
    "Cowboy": 0.04,
    "Hired Gun": 0.08,
    "Gunslinger": 0.16,
    "Legend": 0.32
}

# 상점
SHOP_ITEMS = {
    "Schofield": {
        "price": 350
    },
    "Ranger": {
        "price": 350
    },
    "gun_upgrade": {
        "price": 100,
        "purchased": 0
    },
    "armor_upgrade": {
        "price": 100,
        "purchased": 0
    }
}