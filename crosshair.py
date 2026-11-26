import random
from config import WIDTH, HEIGHT, GUNS, RADIUS_MIN, RADIUS_MAX


def control_crosshair(dash, pressed, cross_x, cross_y):
    speed_moving = 1.2 if dash else 0.7

    if "w" in pressed:
        cross_y -= speed_moving
    if "a" in pressed:
        cross_x -= speed_moving
    if "s" in pressed:
        cross_y += speed_moving
    if "d" in pressed:
        cross_x += speed_moving

    return cross_x, cross_y


def wobble(cross_x, cross_y, wobble_vx, wobble_vy, wobble_ay):
    if wobble_vy <= -0.9 or wobble_vy >= 0.9:
#    if wobble_vy <= -0.5 or wobble_vy >= 0.5:
        wobble_ay *= -1
    wobble_vy += wobble_ay
    cross_y += wobble_vy

    wobble_vx += random.uniform(-0.08, 0.08)
    wobble_vx *= 0.95
    cross_x += wobble_vx
#    cross_x += random.uniform(-2, 2)  # 겁쟁이 모드

    return cross_x, cross_y, wobble_vx, wobble_vy, wobble_ay


def limit_position(cross_x, cross_y):
    cross_x = max(0, min(cross_x, WIDTH))
    cross_y = max(0, min(cross_y, HEIGHT))

    return cross_x, cross_y


def update_radius(radius, is_in_cover, current_gun, fired, moving, dash):
    if is_in_cover:
        radius = 13
    else:
        if fired:
            radius += GUNS[current_gun["id"]]["bloom"]
        elif dash:
            radius += 0.5
        elif moving:
            radius += 0.03
        else:
            radius -= 0.02 + 0.48 * (radius - RADIUS_MIN) / (RADIUS_MAX - RADIUS_MIN)
#            radius -= 0.03 + 0.27 * (radius - RADIUS_MIN) / (RADIUS_MAX - RADIUS_MIN)

    radius = max(RADIUS_MIN, min(radius, RADIUS_MAX))

    return radius