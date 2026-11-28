from PIL import Image
from config import WIDTH, HEIGHT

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

#OUTLAW = {} # 2:5
#for state in ("idle", "disarmed", "dead"):
#    OUTLAW[state] = Image.open(f'./assets/images/outlaw_{state}.png').convert("RGBA")
#    OUTLAW[state] = OUTLAW[state].resize((120, 180), Image.LANCZOS)

#BANDIDO = {} # 2:5
#for state in ("idle", "disarmed", "dead"):
#    BANDIDO[state] = Image.open(f'./assets/images/BANDIDO_{state}.png').convert("RGBA")
#    BANDIDO[state] = BANDIDO[state].resize((120, 180), Image.LANCZOS)

#BRAVE = {} # 2:5
#for state in ("idle", "disarmed", "dead"):
#    BRAVE[state] = Image.open(f'./assets/images/BRAVE_{state}.png').convert("RGBA")
#    BRAVE[state] = BRAVE[state].resize((120, 180), Image.LANCZOS)

CYLINDERS = {} # 1:1
for n in range(7):
    CYLINDERS[n] = Image.open(f'./assets/images/Cylinder_{n}.png').convert("RGBA")
    CYLINDERS[n] = CYLINDERS[n].resize((40, 40), Image.LANCZOS)