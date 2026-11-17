import pygame
import random

# 초기화
pygame.init()

WIDTH = 240
HEIGHT = 240
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("조준점 실험")

clock = pygame.time.Clock()

BACKGROUND = pygame.image.load('./assets/images/sunset.png')
TARGET = pygame.image.load('./assets/images/target.png').convert_alpha()
TARGET = pygame.transform.scale(TARGET, (60, 60))

shots = []

# 색상
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 50, 50)
GREEN = (50, 255, 50)

# 초기값
x = WIDTH // 2
y = HEIGHT // 2

v = 0
a = 0.01

r = 10

RADIUS_MIN = 3
RADIUS_MAX = 25

running = True

while running:
    # 초기화
    fired = False
    speed_moving = 0.5

    # FPS 설정
    clock.tick(60)

    # 이벤트 처리
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                fired = True

    # 키 입력
    key = pygame.key.get_pressed()

    # 대시 확인
    if key[pygame.K_LSHIFT]:
        speed_moving = 1.0

    # 조준점 이동
    if key[pygame.K_w]:
        y -= speed_moving
    if key[pygame.K_a]:
        x -= speed_moving
    if key[pygame.K_s]:
        y += speed_moving
    if key[pygame.K_d]:
        x += speed_moving

    # 조준점 흔들림
    if v <= -0.5 or v >= 0.5:
        a *= -1

    v += a
    y += v

    # 이동 및 대시 여부
    moving = (
        key[pygame.K_w] or
        key[pygame.K_a] or
        key[pygame.K_s] or
        key[pygame.K_d]
    )
    dash = (
        key[pygame.K_LSHIFT] and
        moving
    )

    # 탄착점 계산 및 추가, 피격 판정 (반지름 변화 전 !!!)
    if fired:
        while True:
            dx = random.uniform(-r, r)
            dy = random.uniform(-r, r)

            if dx**2 + dy**2 <= r**2:
                break

        hit_x = x + dx
        hit_y = y + dy
        shots.append([hit_x, hit_y, 30])

        if (120 <= hit_x < 120 + TARGET.get_width() and 120 <= hit_y < 120 + TARGET.get_height()):          # 1단계: 이미지 사각형 안인가?
            local_x = int(hit_x - 120)            # 2단계: 이미지 안 좌표로 변환
            local_y = int(hit_y - 120)

            if TARGET.get_at((local_x, local_y)).a > 0:     # 3단계: 불투명한가?
#                hits += 1
                print("HIT")

    # 반지름 변화
    if fired:
        r += 5
    elif dash:
        r += 0.5
    elif moving:
        r += 0.03
    else:
        r -= 0.09

    # 위치 및 반지름 제한
    x = max(0, min(x, WIDTH))
    y = max(0, min(y, HEIGHT))
    r = max(RADIUS_MIN, min(r, RADIUS_MAX))

    # 배경 띄우기
    screen.blit(BACKGROUND, (0, 0))

    # 과녁판 그리기
    screen.blit(TARGET, (120, 120))

    # 조준점 그리기
    pygame.draw.circle(
        screen,
        GREEN,
        (int(x), int(y)),
        int(r),
        2
    )

    # 조준점 중앙 그리기
#    pygame.draw.circle(
#        screen,
#        GREEN,
#        (int(x), int(y)),
#        2
#    )

    # 탄착점 그리기 및 시간 줄이기
    for s in shots:
        pygame.draw.circle(
            screen,
            GREEN,
            (int(s[0]), int(s[1])),
            2
        )
        s[2] -= 1

    shots = [s for s in shots if s[2] > 0]

    pygame.display.flip()

pygame.quit()