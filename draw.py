import random

from PIL import Image, ImageDraw, ImageEnhance, ImageFont
from config import WIDTH, HEIGHT, RED, GREEN, WHITE, YELLOW, HP_RANKS
from assets import BACKGROUNDS, PLAYER_IDLE, ENEMY, CYLINDERS, BLACK_SCREEN, ITEMS

FONT_25 = ImageFont.load_default(size=25)
FONT_15 = ImageFont.load_default(size=15)


def draw_field(enemies, shots, camera_y):
    img = BACKGROUNDS["playing"].copy()
    draw = ImageDraw.Draw(img)

    # 적
    for enemy in enemies:
        if enemy["flash"] > 0:
            continue

        enemy_img = ENEMY[enemy["name"]][enemy["state"]]
        
        w, h = enemy_img.size
        enemy_img = enemy_img.resize((int(w*enemy["scale"]), int(h*enemy["scale"])))

        img.paste(enemy_img, (enemy["x"], enemy["y"]), enemy_img)

    # 탄착점
    for sx, sy, _ in shots:
        draw.ellipse((sx - 2, sy - 2, sx + 2, sy + 2), fill=WHITE)
    
    # 플레이어
    if enemies and "boss" in enemies[0]["name"]:
        img.paste(PLAYER_IDLE, (-50, 60), PLAYER_IDLE)

    # 카메라 이동 (배경 자르기)
    img = img.crop(
        (0, int(camera_y), WIDTH, HEIGHT + int(camera_y))  # (왼, 위, 오, 아래)
    )

    return img


def draw_ui(img, cross_x, cross_y, r, hp_ratio, current_gun, hit_timer, camera_y):
    draw = ImageDraw.Draw(img)

    # 피격 시 UI 흔들림
    dx = random.randint(-4, 4) if hit_timer > 0 else 0
    dy = random.randint(-4, 4) if hit_timer > 0 else 0

    # 조준점
    if camera_y == 0:
        cross_x += dx
        cross_y += dy

        hp_color = get_hp_rank(hp_ratio)

        draw.ellipse((cross_x - r , cross_y - r, cross_x + r, cross_y + r), 
            outline=WHITE if hit_timer > 0 else hp_color, width=2)
        draw.ellipse((cross_x - 1 , cross_y - 1, cross_x + 1, cross_y + 1), 
            fill=WHITE if hit_timer > 0 else GREEN)
#        draw.point((cross_x, cross_y), 
#            fill=WHITE if hit_timer > 0 else GREEN)

    # 현재 총
    draw.text((30 + dx , 200 + dy), f'{current_gun["id"]}', fill=WHITE, font = FONT_15)
    img.paste(ITEMS[current_gun["id"]], (10 + dx, 180 + dy), ITEMS[current_gun["id"]])

    # 실린더 (남은 탄 수)
    img.paste(CYLINDERS[current_gun["ammo"]], (170 + dx, 170 + dy), CYLINDERS[current_gun["ammo"]])

    return img


def draw_playing(enemies, shots, cross_x, cross_y, r, current_gun, camera_y):
    img = draw_field(enemies, shots, camera_y)
    img = draw_ui(img, camera_y, cross_x, cross_y, r, current_gun)

    return img


def draw_clear(img, player_record, money, fame, rank):
    img = img.copy()
    draw = ImageDraw.Draw(img)

    # 돈
    draw.text((35, 80), f'${player_record["money"]}  (+{money})', fill=WHITE, font = FONT_25)

    # 명성
    draw.text((35, 120), f'{rank}  (+{fame})', fill=WHITE, font = FONT_25)

    return img


def draw_intermission(item, price, discounted, money):
    img = BACKGROUNDS["intermission"].copy()
    img.paste(ITEMS[item], (80, 90), ITEMS[item])

    draw = ImageDraw.Draw(img)

    # 상품 이름
    draw.text((75, 135), f"{item}", fill=WHITE, font = FONT_15)

    # 가격
    draw.text((75, 160), f"price ${price}",
            fill=RED if money < price else WHITE)
    draw.text((75, 170), f"SALE ${discounted}",
            fill=RED if money < discounted else YELLOW, font = FONT_15)

    # 보유 금액
    draw.text((22, 192), f"${money}", fill=WHITE, font = FONT_15)

    # 조작 안내
    draw.text((22, 213), "[A] to Buy  [B] for Next Stage", fill=WHITE, font = FONT_15)

    return img


def apply_grayscale(img, ratio):
    # 체력 비율 계산 (0.0 ~ 1.0)
    ratio = max(0, min(1, ratio))

    # 화면의 채도 조절
    enhancer = ImageEnhance.Color(img)
    img = enhancer.enhance(max(0, ratio - 0.1) / 0.9)

    return img


def update_fade(img, load_timer, fade_dir, dt):
    if load_timer == 0.0:
        fade_dir = +1
    elif load_timer == 1.0:
        fade_dir = -1

    load_timer += dt * fade_dir
    load_timer = max(0.0, min(1.0, load_timer))

    img = Image.blend(BLACK_SCREEN, img.convert("RGB"), load_timer)

    return img, load_timer, fade_dir


def get_hp_rank(ratio):
    ratio = max(0, min(1, ratio))

    for threshold, rank in HP_RANKS:
        if ratio >= threshold:
            return rank