import pygame
from config import DOUBLE_TAP_TIME


def get_input(current_pressed, pressed_time):
    for name in current_pressed:
        current_pressed[name] = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            current_pressed["quit"] = True

        if event.type == pygame.KEYDOWN:
            pressed_time = pygame.time.get_ticks()

            if event.key == pygame.K_w:
                current_pressed["up"] = True
            if event.key == pygame.K_a:
                current_pressed["left"] = True
            if event.key == pygame.K_s:
                current_pressed["down"] = True
            if event.key == pygame.K_d:
                current_pressed["right"] = True
            if event.key == pygame.K_k:     # A 버튼
                current_pressed["A"] = True

    key = pygame.key.get_pressed()
    return pressed_time, key


def is_dash(moving, dash, current_pressed, pressed_time, last):
    if not moving:
        return False

    if dash:
        return True

    if last["key"] is None:
        return False

    if current_pressed[last["key"]] and (pressed_time - last["time"] <= DOUBLE_TAP_TIME):
        return True

    return False