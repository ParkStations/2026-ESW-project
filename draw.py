import pygame
from config import GREEN


def draw_all(screen, background, player_img, enemies, cross_x, cross_y, r, shots):
    screen.blit(background, (0, 0))          # 배경
    screen.blit(player_img, (-140, 40))      # 플레이어

    for enemy in enemies:
        screen.blit(enemy["image"], (enemy["x"], enemy["y"]))

    # 조준점
    pygame.draw.circle(screen, GREEN, (int(cross_x), int(cross_y)), int(r), 2)

    # 탄착점
    for shot in shots:
        pygame.draw.circle(screen, GREEN, (int(shot[0]), int(shot[1])), 2)