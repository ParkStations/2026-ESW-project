from PIL import Image, ImageDraw, ImageEnhance, ImageFont
from config import GREEN, RED, WHITE, YELLOW, WIDTH, HEIGHT
from assets import BACKGROUND, PLAYER_IDLE, ENEMY, CYLINDERS, BLACK_SCREEN, INTERMISSION, ITEMS

FONT_25 = ImageFont.load_default(size=25)
FONT_15 = ImageFont.load_default(size=15)


def draw_all(enemies, cross_x, cross_y, r, shots, current_gun, camera_y):
    img = BACKGROUND.copy()                                                  # 배경 복사 (매 프레임 새 도화지)

    draw = ImageDraw.Draw(img)

    for enemy in enemies:                                                    # 적 (먼 순서대로 적>탄착점>조준점>플레이어)
        if enemy["flash"] > 0:
            continue

        enemy_img = ENEMY[enemy["name"]][enemy["state"]]
        
        w, h = enemy_img.size
        enemy_img = enemy_img.resize((int(w*enemy["scale"]), int(h*enemy["scale"])))

        img.paste(enemy_img, (enemy["x"], enemy["y"]), enemy_img)


    for sx, sy, _ in shots:                                                  # 탄착점
        draw.ellipse(
            (sx - 1, sy - 1, sx + 1, sy + 1),
            fill=WHITE
        )

    if camera_y == 0:
        draw.ellipse(                                                        # 조준점
            (cross_x - r, cross_y - r, cross_x + r, cross_y + r),
            outline=GREEN,
            width=1
        )
        draw.point((cross_x, cross_y), fill=GREEN)

    if enemies and "boss" in enemies[0]["name"]:                             # 플레이어
        img.paste(PLAYER_IDLE, (-50, 60), PLAYER_IDLE)

    img = img.crop(
        (0, int(camera_y), WIDTH, HEIGHT + int(camera_y))                    # (왼, 위, 오, 아래)
    )

    img.paste(CYLINDERS[current_gun["ammo"]], (170, 170), CYLINDERS[current_gun["ammo"]]) # 실린더 (남은 탄)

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
    img = INTERMISSION.copy()
    img.paste(ITEMS[item], (130, 90), ITEMS[item])

    draw = ImageDraw.Draw(img)

    # 상품 이름
    draw.text((125, 142), f"{item}", fill=WHITE, font = FONT_15)

    # 가격
    draw.text((125, 165), f"SALE ${discounted}",
            fill=RED if money < discounted else YELLOW, font = FONT_15)
    draw.text((175, 183), f"${price}",
            fill=RED if money < price else WHITE)

    # 보유 금액
    draw.text((5, 197), f"MONEY: ${money}", fill=WHITE, font = FONT_15)

    # 조작 안내
#    draw.text((30, 190), "A: BUY   B: SKIP", fill=WHITE)
    draw.text((5, 212), "Press [A] to Buy  Press [B] for Next Stage", fill=WHITE, font = FONT_15)

    return img


def apply_grayscale(img, hp, max_hp):
    # 체력 비율 계산 (0.0 ~ 1.0)
    ratio = max(0, min(1, hp / max_hp))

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