from PIL import Image
from config import WIDTH, HEIGHT

# 이미지 불러오기
HOME = Image.open('./assets/images/home.png').convert("RGBA")
HOME = HOME.resize((WIDTH, HEIGHT))

BACKGROUND = Image.open('./assets/images/sunset.png').convert("RGBA")
BACKGROUND = BACKGROUND.resize((WIDTH, 400))

INTERMISSION = Image.open('./assets/images/intermission.png').convert("RGBA")

PLAYER_IDLE = Image.open('./assets/images/player_idle.png').convert("RGBA")
PLAYER_IDLE = PLAYER_IDLE.resize((140, 350), Image.LANCZOS)

ENEMY = {} # 2:5
for name in ("outlaw", "bandido", "brave", "outlaw_boss", "bandido_boss", "brave_boss"):
    ENEMY[name] = {}
    
    for state in ("idle", "disarmed", "dead"):
        ENEMY[name][state] = Image.open(f'./assets/images/{name}_{state}.png').convert("RGBA")
        ENEMY[name][state] = ENEMY[name][state].resize((60, 150), Image.LANCZOS)

CYLINDERS = {} # 1:1
for n in range(7):
    CYLINDERS[n] = Image.open(f'./assets/images/Cylinder_{n}.png').convert("RGBA")
    CYLINDERS[n] = CYLINDERS[n].resize((40, 40), Image.LANCZOS)

BLACK_SCREEN = Image.new("RGB", (WIDTH, HEIGHT), "black")

ITEMS = {}
for name in ("Schofield", "Ranger", "Cattleman", "gun_upgrade", "armor_upgrade"):
    ITEMS[name] = Image.open(f'./assets/images/item_{name}.png').convert("RGBA")
    ITEMS[name] = ITEMS[name].resize((80, 40), Image.LANCZOS)
