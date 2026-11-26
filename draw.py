from PIL import ImageDraw
from config import GREEN, RED


def draw_all(background, player_img, enemies, cross_x, cross_y, r, shots):
    img = background.copy()                                                  # 배경 복사 (매 프레임 새 도화지)

    for enemy in enemies:                                                    # 적 (먼 순서대로)
        img.paste(enemy["image"], (enemy["x"], enemy["y"]), enemy["image"])

    draw = ImageDraw.Draw(img)

    for sx, sy, _ in shots:                                                  # 탄착점
        draw.ellipse(
            (sx - 2, sy - 2, sx + 2, sy + 2),
            fill=RED
        )

    draw.ellipse(                                                            # 조준점
        (cross_x - r, cross_y - r, cross_x + r, cross_y + r),
        outline=GREEN,
        width=1
    )
    draw.line([(cross_x - r, cross_y), (cross_x + r, cross_y)], fill=GREEN, width=1)
    draw.line([(cross_x, cross_y - r), (cross_x, cross_y + r)], fill=GREEN, width=1)

    img.paste(                                                               # 플레이어
        player_img,
        (-140, 40),
        player_img
    )

    return img