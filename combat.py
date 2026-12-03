import random
from config import GUNS, PART_MULT
from assets import ENEMY


def pick_shot_point(cross_x, cross_y, r):
    while True:
        dx = random.uniform(-r, r)
        dy = random.uniform(-r, r)

        if dx**2 + dy**2 <= r**2:
            break

    return cross_x + dx, cross_y + dy


def hit_part(hit_x, hit_y, enemy):
    img = ENEMY[enemy["name"]][enemy["state"]]

    w, h = img.size
    img = img.resize((int(w*enemy["scale"]), int(h*enemy["scale"])))

    width, height = img.size
    
    # 적 생성 위치 기준 탄착점 좌표
    local_x = int(hit_x - enemy["x"])
    local_y = int(hit_y - enemy["y"])

    # 이미지 밖?
    if not (0 <= local_x < width and 0 <= local_y < height):
        return None

    # 투명 픽셀?
    if img.getpixel((local_x, local_y))[3] == 0:
        return None

    # 명중, 부위 판별
    for body_part, (left, right, top, bottom) in enemy["zones"].items():
        if width * left <= local_x < width * right and height * top <= local_y < height * bottom:
            return body_part

    return "body"


def fire_shot(cross_x, cross_y, r, current_gun, enemies, shots, stage_record):
    gun = GUNS[current_gun["id"]]
    
    fire_cooldown = gun["fire_interval"]
    current_gun["ammo"] -= 1
    stage_record["total_shots"] += 1

    hit_x, hit_y = pick_shot_point(cross_x, cross_y, r)
    shots.append([hit_x, hit_y, 0.5])

    for enemy in enemies:
        if enemy["state"] != "idle":
            continue

        part = hit_part(hit_x, hit_y, enemy)

        if part:
            stage_record["hit_shots"] += 1

            damage = gun["damage"] + current_gun["upgrade"]
            enemy["hp"] -= damage * PART_MULT[part]
            print(part, "hp:", enemy["hp"])

            if enemy["hp"] <= 0:
                if part == "arm":
                    enemy["state"] = "disarmed"
                    kill_type = "disarmed"
                elif part == "head":
                    enemy["state"] = "dead"
                    kill_type = "headshot"
                else:
                    enemy["state"] = "dead"
                    kill_type = "bodyshot"

                if "boss" in enemy["name"]:
                    stage_record["boss_kill_type"] = kill_type
                else:
                    stage_record[kill_type] += 1

                break

            enemy["flash"] = 0.1
            break

    return fire_cooldown


def update_shots(shots, dt):
    for shot in shots:
        shot[2] -= dt

    return [shot for shot in shots if shot[2] > 0]
    

def update_enemies(enemies, dt):
    for enemy in enemies:
        if enemy["state"] != "idle":
            continue
        
        enemy["flash"] = max(0, enemy.get("flash", 0) - dt)

    return enemies


def enemy_attack(enemies, is_in_cover, dt, player_hp):
    damaged = False
    for enemy in enemies:
        if enemy["state"] != "idle":
            continue

        enemy["attack_timer"] -= dt

        if enemy["attack_timer"] <= 0:
            accuracy = enemy["attack_accuracy"] / 3 if is_in_cover else enemy["attack_accuracy"]

            if random.random() < accuracy:
                player_hp -= enemy["attack_damage"]
                damaged = True
                print("적 공격 성공! hp:", player_hp)
            else:
                print("적 공격 실패! hp:", player_hp)

            enemy["attack_timer"] = enemy["attack_interval"]

    return player_hp, damaged