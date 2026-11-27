from PIL import ImageDraw, ImageEnhance
from config import GREEN, RED, WHITE


def draw_all(background, player_img, enemies, cross_x, cross_y, r, shots):
    img = background.copy()                                                  # 배경 복사 (매 프레임 새 도화지)

    for enemy in enemies:                                                    # 적 (먼 순서대로 적>탄착점>조준점>플레이어)
        if enemy["flash"] >= 0:
            continue
        img.paste(enemy["image"], (enemy["x"], enemy["y"]), enemy["image"])

    draw = ImageDraw.Draw(img)

    for sx, sy, _ in shots:                                                  # 탄착점
        draw.ellipse(
            (sx - 1, sy - 1, sx + 1, sy + 1),
            fill=WHITE
        )

    draw.ellipse(                                                            # 조준점
        (cross_x - r, cross_y - r, cross_x + r, cross_y + r),
        outline=GREEN,
        width=1
    )
    draw.point((cross_x, cross_y), fill=GREEN)

    img.paste(                                                               # 플레이어
        player_img,
        (-140, 40),
        player_img
    )

    return img


def apply_grayscale(img, hp, max_hp):
    # 체력 비율 계산 (0.0 ~ 1.0)
    ratio = max(0, min(1, hp / max_hp))

    # 화면의 채도 조절
    enhancer = ImageEnhance.Color(img)
    img = enhancer.enhance(ratio)

    return img