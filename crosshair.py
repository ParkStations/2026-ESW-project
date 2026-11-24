import pygame
import random
from config import WIDTH, HEIGHT, GUNS, RADIUS_MIN, RADIUS_MAX


def control_crosshair(dash, key, cross_x, cross_y):
    speed_moving = 1.0 if dash else 0.5

    if key[pygame.K_w]:
        cross_y -= speed_moving
    if key[pygame.K_a]:
        cross_x -= speed_moving
    if key[pygame.K_s]:
        cross_y += speed_moving
    if key[pygame.K_d]:
        cross_x += speed_moving

    return cross_x, cross_y


def wobble(cross_x, cross_y, wobble_vx, wobble_vy, wobble_ay):
    if wobble_vy <= -0.5 or wobble_vy >= 0.5:
        wobble_ay *= -1
    wobble_vy += wobble_ay
    cross_y += wobble_vy

    wobble_vx += random.uniform(-0.07, 0.07)
    wobble_vx *= 0.95
    cross_x += wobble_vx
#    cross_x += random.uniform(-2, 2)  # 겁쟁이 모드

    return cross_x, cross_y, wobble_vx, wobble_vy, wobble_ay


def limit_position(cross_x, cross_y):
    cross_x = max(0, min(cross_x, WIDTH))
    cross_y = max(0, min(cross_y, HEIGHT))

    return cross_x, cross_y


def update_radius(radius, current_gun, fired, moving, dash):
    if fired:
        radius += GUNS[current_gun["id"]]["bloom"]
    elif dash:
        radius += 0.5
    elif moving:
        radius += 0.03
    else:
        radius -= 0.03 + 0.22 * (radius - RADIUS_MIN) / (RADIUS_MAX - RADIUS_MIN)

    radius = max(RADIUS_MIN, min(radius, RADIUS_MAX))

    return radius