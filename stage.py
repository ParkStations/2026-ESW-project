from config import MOB_TYPES, STAGES
import random


def random_stage():
    mob_name = random.choice(["outlaw", "bandido", "brave"])
    count = random.randint(1, 3)

    positions = [
        (60, 50),
        (10, 50),
        (110, 50)
    ]

    return {
        "mobs": (mob_name, count),
        "positions": random.sample(positions, count),
        "first_attack_delay": 3.0
    }


#def spawn_enemies(current_phase, images):
def spawn_enemies(current_phase):
    enemies = []
    i = 0

    mob_name, count = current_phase["mobs"]
    mob_data = MOB_TYPES[mob_name]

    for _ in range(count):
        x, y = current_phase["positions"][i]
        i += 1

        enemies.append(
            {
                "name": mob_name, "state": "idle",
#               "image": images[mob_data["image"]],
                "x": x, "y": y,
                "zones": mob_data["zones"],
                "hp": mob_data["hp"], "condition": None, "flash": 0,
                "attack_interval": mob_data["attack_interval"],
                "attack_damage": mob_data["attack_damage"],
                "attack_accuracy": mob_data["attack_accuracy"],
                "attack_timer": current_phase["first_attack_delay"]
            }
        )

    return enemies


def advance_phase(stage, phase):
    if phase < len(STAGES[stage]) - 1:            # 다음 페이즈 O?
        phase += 1
        state = "playing"
        print("phase", phase + 1)
    elif stage < len(STAGES) - 1:                 # 다음 스테이지 O?
        stage += 1
        phase = 0
        state = "intermission"
        print("stage", stage + 1)
    else:                                         # 게임 끝
        print("clear")
        return stage, phase, [], "clear"

    return stage, phase, spawn_enemies(random_stage()), state