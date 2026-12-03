import random
from config import WIDTH, HEIGHT, GUNS, RADIUS_MIN, RADIUS_MAX, DOUBLE_TAP_TIME


def is_dash(moving, dash, just_pressed, now, last):
    if not moving:
        return False

    if dash:
        return True

    for k in ("up", "left", "down", "right"):
        if k in just_pressed:
            double_tap = (last["key"] == k and now - last["time"] <= DOUBLE_TAP_TIME)

            if double_tap:
                last["key"] = None
                last["time"] = 0
            else:
                last["key"] = k
                last["time"] = now

            return double_tap

    return False


def control_crosshair(dash, dt, pressed, cross_x, cross_y):
    speed_moving = 78 * dt if dash else 36 * dt
#    speed_moving = 1.3 if dash else 0.6

    if "up" in pressed:
        cross_y -= speed_moving
    if "left" in pressed:
        cross_x -= speed_moving
    if "down" in pressed:
        cross_y += speed_moving
    if "right" in pressed:
        cross_x += speed_moving

    return cross_x, cross_y


def wobble(cross_x, cross_y, wobble_vx, wobble_vy, wobble_ay):
    if wobble_vy <= -0.9 or wobble_vy >= 0.9:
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


def update_radius(radius, is_in_cover, fired, moving, dash, dt, current_gun):
    if is_in_cover:
        radius = 13
    else:
        if fired:
            radius += GUNS[current_gun["id"]]["bloom"]
        elif dash:
#            radius += 0.5
            radius += 30 * dt
        elif moving:
#            radius += 0.03
            radius += 1.8 * dt
        else:
            radius -= (1.2 + GUNS[current_gun["id"]]["recovery"] * ((radius - RADIUS_MIN) / (RADIUS_MAX - RADIUS_MIN))) * dt
#            radius -= 0.02 + GUNS[current_gun["id"]]["recovery"] * ((radius - RADIUS_MIN) / (RADIUS_MAX - RADIUS_MIN))

    radius = max(RADIUS_MIN, min(radius, RADIUS_MAX))

    return radius