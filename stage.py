from config import MOB_TYPES, WIDTH, HEIGHT, FAME_REWARDS, BOUNTY_MULT
from assets import ENEMY
import random

def is_overlap(w, h, cx, cy, cw, ch, positions, scales):
    for i in range(len(positions)):
        px, py = positions[i]
        
        pscale = scales[i]
        pw, ph = int(w * pscale), int(h * pscale)

        if (cx < px + pw and  # 새 적의 왼쪽 < 기존 적의 오른쪽
            cx + cw > px and  # 새 적의 오른쪽 > 기존 적의 왼쪽
            cy < py + ph and  # 새 적의 위쪽 < 기존 적의 아래쪽
            cy + ch > py      # 새 적의 아래쪽 > 기존 적의 위쪽
        ):
            return True
    
    return False


def random_phase(name):
    count = random.randint(1, 1)
    positions = []
    scales = []

    w, h = ENEMY[name]["idle"].size

    for _ in range(count):
        for attempt in range(100):
            cx, cy = random.randint(0, WIDTH - w),random.randint(0, HEIGHT - h)
            
            cscale = max(0.5, min(1.0, cy / (HEIGHT / 4)))
            cw, ch = int(w * cscale), int(h * cscale)

            overlap = is_overlap(w, h, cx, cy, cw, ch, positions, scales)

            if not overlap:
                positions.append((cx, cy))
                scales.append(cscale)
                break

    return {
        "mobs": (name, len(positions)),
        "positions": positions,
        "scales": scales,
        "first_attack_delay": 3.0
    }

def random_stage():
    mob_name = random.choice(["outlaw", "bandido", "brave"])
    STAGE = []

    for _ in range(3):
        STAGE.append(random_phase(mob_name))

    # STAGE[3] = 보스
    bx, by = random.randint(90, 150), random.randint(20, 50)
    STAGE.append({   
        "mobs": (f"{mob_name}_boss", 1),
        "positions": [(bx, by)],
        "scales": [1.0],
        "first_attack_delay": 10.0
        })

    return STAGE


def spawn_enemies(current_phase, stage):
    enemies = []
    i = 0

    mob_name, count = current_phase["mobs"]
    mob_data = MOB_TYPES[mob_name]

    hp_bonus = stage // 3
    damage_bonus = stage // 5

    for _ in range(count):
        x, y = current_phase["positions"][i]
        scale = current_phase["scales"][i]
        i += 1

        enemies.append({
                # 변화 X
                "name": mob_name,
                "zones": mob_data["zones"],
                # 페이즈마다 변화
                "x": x, "y": y,
                "scale": scale,
                # 실시간
                "hp": mob_data["hp"] + hp_bonus,
                "state": "idle",
                "condition": None,
                "flash": 0,
                # 공격 관련
                "attack_interval": mob_data["attack_interval"],
                "attack_accuracy": mob_data["attack_accuracy"],
                "attack_timer": current_phase["first_attack_delay"],
                "attack_damage": mob_data["attack_damage"] + damage_bonus
        })

    return enemies


def advance_phase(stage, phase, current_stage):
    if phase < 3:
        phase += 1
        state = "playing"

    elif phase == 3:
        stage += 1
        phase = 0
        current_stage = random_stage()
        state = "intermission"

    enemies = spawn_enemies(current_stage[phase], stage)

    return stage, phase, enemies, current_stage, state


def calculate_reward(stage_record, bounty=100):
    fame, money = 0, 0

    # 돈
    boss_kill_type = stage_record["boss_kill_type"]
    money = int(bounty * BOUNTY_MULT[boss_kill_type])

    # 명성
    fame += FAME_REWARDS["boss"][boss_kill_type]
    for kill_type in ("bodyshot", "headshot", "disarmed"):
        fame += stage_record[kill_type] * FAME_REWARDS["normal"][kill_type]

    return money, fame


def check_result(player_hp, enemies, phase, state, loading):
    if player_hp <= 0:
        state = "gameover"

    elif enemies and all(enemy["state"] != "idle" for enemy in enemies):
        if phase == 3:
            state = "clear"
        elif not loading:
            loading = True

    return state, loading