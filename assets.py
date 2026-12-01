from PIL import Image
from config import WIDTH, HEIGHT

# 이미지 불러오기
BACKGROUNDS = {} # 2:1
for name in ("title", "playing", "intermission"):
    if name == "playing":
        BACKGROUNDS[name] = Image.open(f'./assets/images/background_{name}.png').convert("RGB")
        BACKGROUNDS[name] = BACKGROUNDS[name].resize((WIDTH, 400))
    else:
        BACKGROUNDS[name] = Image.open(f'./assets/images/background_{name}.png').convert("RGB")
        BACKGROUNDS[name] = BACKGROUNDS[name].resize((WIDTH, HEIGHT))

BLACK_SCREEN = Image.new("RGB", (WIDTH, HEIGHT), "black")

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
    CYLINDERS[n] = CYLINDERS[n].resize((60, 60), Image.LANCZOS)

ITEMS = {} # 2:1
for name in ("Schofield", "Ranger", "Cattleman", "gun_upgrade", "armor_upgrade"):
    ITEMS[name] = Image.open(f'./assets/images/item_{name}.png').convert("RGBA")
    ITEMS[name] = ITEMS[name].resize((80, 40), Image.LANCZOS)