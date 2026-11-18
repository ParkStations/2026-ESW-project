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

PLAYER_IDLE = pygame.image.load('./assets/images/player_idle.png')
PLAYER_IDLE = pygame.transform.scale(PLAYER_IDLE, (288, 384))

target_x, target_y = 120, 120
TARGET = pygame.image.load('./assets/images/target.png').convert_alpha()
TARGET = pygame.transform.scale(TARGET, (60, 60))

shots = []

# 색상
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 50, 50)
GREEN = (50, 255, 50)

# 초기값
running = True

cross_x = WIDTH // 2
cross_y = HEIGHT // 2

wobble_vy = 0
wobble_ay = 0.01
wobble_vx = 0

r = 10

RADIUS_MIN = 3
RADIUS_MAX = 25

# 함수
def get_input():
    fired = False
    quit_requested = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_requested = True

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                fired = True

    key = pygame.key.get_pressed()

    return fired, key, quit_requested

def control_crosshair(key, cross_x, cross_y):
    speed_moving = 0.5
    if key[pygame.K_LSHIFT]:
        speed_moving = 1.0

    if key[pygame.K_w]:
        cross_y -= speed_moving
    if key[pygame.K_a]:
        cross_x -= speed_moving
    if key[pygame.K_s]:
        cross_y += speed_moving
    if key[pygame.K_d]:
        cross_x += speed_moving

    moving = key[pygame.K_w] or key[pygame.K_a] or key[pygame.K_s] or key[pygame.K_d]
    dash = moving and key[pygame.K_LSHIFT]

    return cross_x, cross_y, moving, dash

def wobble(cross_x, cross_y, wobble_vx, wobble_vy, wobble_ay):
    if wobble_vy <= -0.5 or wobble_vy >= 0.5:
        wobble_ay *= -1
    wobble_vy += wobble_ay
    cross_y += wobble_vy

    wobble_vx += random.uniform(-0.1, 0.1)
    wobble_vx *= 0.95
    cross_x += wobble_vx
#   cross_x += random.uniform(-2, 2) # 겁쟁이 모드

    return cross_x, cross_y, wobble_vx, wobble_vy, wobble_ay

def pick_shot_point(cross_x, cross_y, r):
    while True:
        dx = random.uniform(-r, r)
        dy = random.uniform(-r, r)

        if dx**2 + dy**2 <= r**2:
            break

    hit_x = cross_x + dx
    hit_y = cross_y + dy

    return hit_x, hit_y

def is_hit(hit_x, hit_y):
    hit = False

    if (target_x <= hit_x < target_x + TARGET.get_width() and target_y <= hit_y < target_y + TARGET.get_height()):
        local_x = int(hit_x - target_x)            
        local_y = int(hit_y - target_y)

        hit = TARGET.get_at((local_x, local_y)).a > 0

    return hit

def update_radius(r, fired, moving, dash):
    if fired:
        r += 5
    elif dash:
        r += 0.5
    elif moving:
        r += 0.03
    else:
        r -= 0.09

    r = max(RADIUS_MIN, min(r, RADIUS_MAX))

    return r

def limit_position(cross_x, cross_y):
    cross_x = max(0, min(cross_x, WIDTH))
    cross_y = max(0, min(cross_y, HEIGHT))

    return cross_x, cross_y

def update_shots(shots):
    for shot in shots:
        shot[2] -= 1

    shots = [shot for shot in shots if shot[2] > 0]

    return shots

def draw_all(cross_x, cross_y, r, shots):
    screen.blit(BACKGROUND, (0, 0)) # 배경

    screen.blit(PLAYER_IDLE, (-130, 40)) # 플레이어

    screen.blit(TARGET, (target_x, target_y)) # 과녁

    # 조준점 (원)
    pygame.draw.circle(screen, GREEN, (int(cross_x), int(cross_y)), int(r), 2)

    # 조준점 (중앙)
#   pygame.draw.circle(screen, GREEN, (int(cross_x), int(cross_y)), 2)

    # 탄착점
    for shot in shots:
        pygame.draw.circle(screen, GREEN, (int(shot[0]), int(shot[1])), 2)


# main()
while running:
    # FPS 설정
    clock.tick(60)

    # 입력 읽기
    fired, key, quit_requested = get_input()
    if quit_requested:
        running = False

    # 조준점 컨트롤
    cross_x, cross_y, moving, dash = control_crosshair(key, cross_x, cross_y)

    # 조준점 흔들림
    cross_x, cross_y, wobble_vx, wobble_vy, wobble_ay = wobble(cross_x, cross_y, wobble_vx, wobble_vy, wobble_ay)

    # 조준점 좌표 제한
    cross_x, cross_y = limit_position(cross_x, cross_y)

    # 탄착점 계산 및 추가, 피격 판정 (반지름 변화 전 !!!)
    if fired:
        hit_x, hit_y = pick_shot_point(cross_x, cross_y, r)
        shots.append([hit_x, hit_y, 30])

        if is_hit(hit_x, hit_y):
#           hits += 1
            print("HIT")

    # 반지름 변화 (및 크기 제한)
    r = update_radius(r, fired, moving, dash)

    # 탄착점 갱신
    shots = update_shots(shots)

    # 그리기 (및 갱신)
    draw_all(cross_x, cross_y, r, shots)
    pygame.display.flip()

pygame.quit()