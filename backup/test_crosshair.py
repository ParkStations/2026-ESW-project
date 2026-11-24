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
player_hp = 10

target_x, target_y = 160, 160  # 임시
TARGET = pygame.image.load('./assets/images/target.png').convert_alpha()
TARGET = pygame.transform.scale(TARGET, (60, 60))
target = {
    "image": TARGET,
    "x": target_x, "y": target_y,
    "hp": 99,
    "zones": {},  # 특수 판정 없음
}

ENEMY = pygame.image.load('./assets/images/enemy_normal_idle.png').convert_alpha()
ENEMY = pygame.transform.smoothscale(ENEMY, (120, 180))
enemy = {
    "image": ENEMY,
    "x": 60, "y": 50,                             # 임시 좌표
    "hp": 7,                                      # lv.3 hp:7
    "zones": {"head": (0.38, 0.63, 0.11, 0.23)},  # 특수판정 (왼, 오른, 위, 아래) 비율
    "attack_interval": 1.0, "attack_timer": 1.0,
    "attack_damage": 1, "attack_accuracy": 0.6
}

enemies = [enemy]

PART_MULT = {"head": 100, "body": 1, "hat": 0}

GUNS = {
    "Schofield": {
        "name": "Schofield",
        "damage": 3,          # 위력
        "max_ammo": 6,        # 장탄수
        "bloom": 5,           # 반동 (반지름 증가량)
        "fire_interval": 0.3, # 발사 간격(초)
        "reload_time": 1.5,   # 장전 시간(초)
    },
    "Cattleman": {
        "name": "Cattleman",
        "damage": 4,
        "max_ammo": 6,
        "bloom": 6,
        "fire_interval": 0.5,
        "reload_time": 0.4,
    },
    "Ranger": {
        "name": "Ranger",
        "damage": 7,
        "max_ammo": 5,
        "bloom": 10,
        "fire_interval": 0.8,
        "reload_time": 0.8,
    },
}

inventory = [
    {"id": "Cattleman", "ammo": GUNS["Cattleman"]["max_ammo"]},
    {"id": "Ranger", "ammo": GUNS["Ranger"]["max_ammo"]},
    {"id": "Schofield", "ammo": GUNS["Schofield"]["max_ammo"]}
]
holding = 0
current_gun = inventory[holding]
reload_timer = 0
fire_cooldown = 0
fired = False

shots = []

# 색상
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 50, 50)
GREEN = (50, 255, 50)

# 초기값
running = True
state = "playing"

cross_x = WIDTH // 2
cross_y = HEIGHT // 2

wobble_vy = 0
wobble_ay = 0.01
wobble_vx = 0

r = 10

RADIUS_MIN = 3
RADIUS_MAX = 25

DOUBLE_TAP_TIME = 250
current_pressed = {"quit": False, "up": False, "left": False, "down": False, "right": False, "A": False}
last = {"key": None, "time": None}
pressed_time = 0
dash = False
moving = False

# 함수
def get_input(current_pressed, pressed_time):
    # current_pressed 초기화
    for name in current_pressed:
        current_pressed[name] = False

    # 독립 입력으로 판정
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            current_pressed["quit"] = True

        if event.type == pygame.KEYDOWN:
            pressed_time = pygame.time.get_ticks()

            if event.key == pygame.K_w:     # 상 입력
                current_pressed["up"] = True

            if event.key == pygame.K_a:     # 좌 입력
                current_pressed["left"] = True

            if event.key == pygame.K_s:     # 하 입력
                current_pressed["down"] = True

            if event.key == pygame.K_d:     # 우 입력
                current_pressed["right"] = True

            if event.key == pygame.K_k: # A 입력
                current_pressed["A"] = True

    # 연속 입력으로 판정
    key = pygame.key.get_pressed()

    return pressed_time, key


def switch_gun(holding, inventory_size, current_pressed, reload_timer):
    if current_pressed["left"]:
        holding = (holding - 1) % inventory_size
        reload_timer = 0
        print("총 교체", holding)
    elif current_pressed["right"]:
        holding = (holding + 1) % inventory_size
        reload_timer = 0
        print("총 교체", holding)

    return holding, reload_timer


def reload_gun(current_gun, reload_timer, dt):
    if current_gun["ammo"] >= GUNS[current_gun["id"]]["max_ammo"]:
        return 0

    reload_timer += dt

    if reload_timer >= GUNS[current_gun["id"]]["reload_time"]:
        if current_gun["id"] == "Schofield":
            current_gun["ammo"] = GUNS[current_gun["id"]]["max_ammo"]
            print("일괄 장전")
        else:
            current_gun["ammo"] += 1
            print("장전")

        return 0
    
    return reload_timer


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


def control_crosshair(dash, key, cross_x, cross_y):
    if dash:
        speed_moving = 1.0
    else:
        speed_moving = 0.5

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
#   cross_x += random.uniform(-2, 2)  # 겁쟁이 모드

    return cross_x, cross_y, wobble_vx, wobble_vy, wobble_ay


def limit_position(cross_x, cross_y):
    cross_x = max(0, min(cross_x, WIDTH))
    cross_y = max(0, min(cross_y, HEIGHT))

    return cross_x, cross_y


def can_fire(fire_pressed, fire_cooldown, ammo, is_in_cover):
    if is_in_cover or fire_cooldown > 0:
        return False

    if ammo <= 0: 
        return False

    return fire_pressed


def pick_shot_point(cross_x, cross_y, r):
    while True:
        dx = random.uniform(-r, r)
        dy = random.uniform(-r, r)

        if dx**2 + dy**2 <= r**2:
            break

    hit_x = cross_x + dx
    hit_y = cross_y + dy

    return hit_x, hit_y


def hit_part(hit_x, hit_y, obj):
    img = obj["image"]
    width, height = img.get_size()
    local_x = int(hit_x - obj["x"])
    local_y = int(hit_y - obj["y"])

    # 이미지 밖?
    if not (0 <= local_x < width and 0 <= local_y < height):
        return None

    # 투명 픽셀 O?
    if img.get_at((local_x, local_y)).a == 0:
        return None

    # 명중 OK, 부위 판별
    for body_part, (left, right, top, bottom) in obj["zones"].items():
        if width * left <= local_x < width * right and height * top <= local_y < height * bottom:
            return body_part

    return "body"


def fire_shot(cross_x, cross_y, r, current_gun, enemies, shots):
    fire_cooldown = GUNS[current_gun["id"]]["fire_interval"]
    current_gun["ammo"] -= 1

    hit_x, hit_y = pick_shot_point(cross_x, cross_y, r)
    shots.append([hit_x, hit_y, 30])

    for enemy in enemies:
        part = hit_part(hit_x, hit_y, enemy)

        if part:
            enemy["hp"] -= GUNS[current_gun["id"]]["damage"] * PART_MULT.get(part, 0)
            print(part, "hp:", enemy["hp"])
            break

    return fire_cooldown


def update_radius(radius, current_gun, fired, moving, dash):
    if fired:
        radius += GUNS[current_gun["id"]]["bloom"]
    elif dash:
        radius += 0.5
    elif moving:
        radius += 0.03
    else:
        #radius -= 0.09
        radius -= 0.03 + 0.22 * (radius - RADIUS_MIN) / (RADIUS_MAX - RADIUS_MIN)

    radius = max(RADIUS_MIN, min(radius, RADIUS_MAX))

    return radius


def update_shots(shots):
    for shot in shots:
        shot[2] -= 1

    shots = [shot for shot in shots if shot[2] > 0]

    return shots


def enemy_attack(enemies, player_hp, dt):
    for enemy in enemies:
        enemy["attack_timer"] -= dt

        if enemy["attack_timer"] <= 0:
            if random.random() < enemy["attack_accuracy"]:
                player_hp -= enemy["attack_damage"]
                print("적 공격 성공! hp:", player_hp)
            else:
                print("적 공격 실패! hp:", player_hp)

            enemy["attack_timer"] = enemy["attack_interval"]

    return player_hp


def draw_all(cross_x, cross_y, r, shots):
    screen.blit(BACKGROUND, (0, 0)) # 배경

    screen.blit(PLAYER_IDLE, (-140, 40)) # 플레이어

    for enemy in enemies:
        screen.blit(enemy["image"], (enemy["x"], enemy["y"]))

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
    dt = clock.tick(60) / 1000

    # 입력 받기
    pressed_time, key = get_input(current_pressed, pressed_time)
    if current_pressed["quit"]:
        running = False

    # 플레이 분기
    if state == "playing":
        # 엄폐 모드 (총 변경 및 장전)
        is_in_cover = key[pygame.K_m]

        if is_in_cover:
            holding, reload_timer = switch_gun(holding, len(inventory), current_pressed, reload_timer)

            current_gun = inventory[holding]
            
            reload_timer = reload_gun(current_gun, reload_timer, dt)

        else:
            # 대시 판단
            moving = key[pygame.K_w] or key[pygame.K_a] or key[pygame.K_s] or key[pygame.K_d]
            dash = is_dash(moving, dash, current_pressed, pressed_time, last)

            for current_key in ("up", "left", "down", "right"):
                if current_pressed[current_key]:
                    last["key"] = current_key
                    last["time"] = pressed_time

            # 조준점 컨트롤
            cross_x, cross_y = control_crosshair(dash, key, cross_x, cross_y)

            # 조준점 흔들림
            cross_x, cross_y, wobble_vx, wobble_vy, wobble_ay = wobble(cross_x, cross_y, wobble_vx, wobble_vy, wobble_ay)

            # 조준점 좌표 제한
            cross_x, cross_y = limit_position(cross_x, cross_y)

            # 탄착점 계산 및 추가, 피격 판정 (반지름 변화 전 !!!)
            fire_cooldown = max(0, fire_cooldown - dt)
            fired = can_fire(current_pressed["A"], fire_cooldown, current_gun["ammo"], is_in_cover)

            if fired:
                fire_cooldown = fire_shot(cross_x, cross_y, r, current_gun, enemies, shots)

            if current_pressed["A"] and current_gun["ammo"] <= 0:
                print("딸깍")

            enemies = [enemy for enemy in enemies if enemy["hp"] > 0]

            # 반지름 변화 (및 크기 제한)
            r = update_radius(r, current_gun, fired, moving, dash)

            # 탄착점 갱신
            shots = update_shots(shots)

            # 적 공격 (및 플레이어 hp 갱신)
            #player_hp = enemy_attack(enemies, player_hp, dt)

            if player_hp <= 0:
                state = "gameover"
                print(state)
            elif len(enemies) == 0:
                state = "clear"
                print(state)
   
    elif state == "gameover" or state == "clear":
        if key[pygame.K_RETURN]:
            running = False

    # 그리기 (및 갱신)
    draw_all(cross_x, cross_y, r, shots)
    pygame.display.flip()

pygame.quit()