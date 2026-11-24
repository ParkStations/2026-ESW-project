import pygame

from config import WIDTH, HEIGHT, GUNS, STAGES
from input_handler import get_input, is_dash
from crosshair import control_crosshair, wobble, limit_position, update_radius
from gun import switch_gun, reload_gun, can_fire
from combat import fire_shot, update_shots, enemy_attack
from draw import draw_all
from stage import spawn_enemies

# 초기화
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("조준점 실험")
clock = pygame.time.Clock()

# 이미지 (set_mode 이후 !!!!)
BACKGROUND = pygame.image.load('./assets/images/sunset.png')

PLAYER_IDLE = pygame.image.load('./assets/images/player_idle.png')
PLAYER_IDLE = pygame.transform.scale(PLAYER_IDLE, (288, 384))

ENEMY = pygame.image.load('./assets/images/enemy_normal_idle.png').convert_alpha()
ENEMY = pygame.transform.smoothscale(ENEMY, (120, 180))

# 적
IMAGES = {"enemy_normal": ENEMY}

stage = 0
phase = 0
enemies = spawn_enemies(STAGES[stage][phase], IMAGES)

# 플레이어
player_hp = 50

inventory = [
    {"id": "Cattleman", "ammo": GUNS["Cattleman"]["max_ammo"]},
    {"id": "Ranger", "ammo": GUNS["Ranger"]["max_ammo"]},
    {"id": "Schofield", "ammo": GUNS["Schofield"]["max_ammo"]},
]
holding = 0
current_gun = inventory[holding]
reload_timer = 0
fire_cooldown = 0
fired = False
shots = []

# 상태
running = True
state = "playing"

cross_x = WIDTH // 2
cross_y = HEIGHT // 2
r = 10

wobble_vy = 0
wobble_ay = 0.01
wobble_vx = 0

current_pressed = {"quit": False, "up": False, "left": False, "down": False, "right": False, "A": False}
last = {"key": None, "time": None}
pressed_time = 0
dash = False
moving = False

while running:
    dt = clock.tick(60) / 1000

    pressed_time, key = get_input(current_pressed, pressed_time)
    if current_pressed["quit"]:
        running = False

    if state == "playing":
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

            # 조준점
            cross_x, cross_y = control_crosshair(dash, key, cross_x, cross_y)
            cross_x, cross_y, wobble_vx, wobble_vy, wobble_ay = wobble(cross_x, cross_y, wobble_vx, wobble_vy, wobble_ay)
            cross_x, cross_y = limit_position(cross_x, cross_y)

            # 발사 (반지름 변화 전)
            fire_cooldown = max(0, fire_cooldown - dt)
            fired = can_fire(current_pressed["A"], fire_cooldown, current_gun["ammo"], is_in_cover)

            if fired:
                fire_cooldown = fire_shot(cross_x, cross_y, r, current_gun, enemies, shots)

            if current_pressed["A"] and current_gun["ammo"] <= 0:
                print("딸깍")

            enemies = [e for e in enemies if e["hp"] > 0]

            r = update_radius(r, current_gun, fired, moving, dash)
            shots = update_shots(shots)

            player_hp = enemy_attack(enemies, player_hp, dt)

            if player_hp <= 0:
                state = "gameover"
                print(state)
                
            elif len(enemies) == 0:
                if phase < len(STAGES[stage]) - 1:          # 다음 페이즈가 있으면
                    phase += 1
                    enemies = spawn_enemies(STAGES[stage][phase], IMAGES)
                    print("phase", phase + 1)

                elif stage < len(STAGES) - 1:               # 마지막 페이즈(보스)였고 다음 스테이지가 있으면
                    stage += 1
                    phase = 0
                    enemies = spawn_enemies(STAGES[stage][phase], IMAGES)
                    print("stage", stage + 1)

                else:                                       # 마지막 스테이지의 보스까지 끝
                    state = "clear"
                    print(state)

    elif state == "gameover" or state == "clear":
        if key[pygame.K_RETURN]:
            running = False

    draw_all(screen, BACKGROUND, PLAYER_IDLE, enemies, cross_x, cross_y, r, shots)
    pygame.display.flip()

pygame.quit()