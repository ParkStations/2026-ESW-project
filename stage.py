from config import MOB_TYPES, STAGES


def spawn_enemies(current_phase, images):
    enemies = []
    i = 0

    mob_name, count = current_phase["mobs"]
    mob_data = MOB_TYPES[mob_name]

    for _ in range(count):
        x, y = current_phase["positions"][i]
        i += 1

        enemies.append(
        {
            "image": images[mob_data["image"]],
            "x": x, "y": y,
            "hp": mob_data["hp"],
            "zones": mob_data["zones"],
            "attack_interval": mob_data["attack_interval"],
            "attack_damage": mob_data["attack_damage"],
            "attack_accuracy": mob_data["attack_accuracy"],
            "attack_timer": current_phase["first_attack_delay"],
            "flash": 0
        }
        )

    return enemies


def advance_phase(stage, phase, images):
    if phase < len(STAGES[stage]) - 1:            # 다음 페이즈 O?
        phase += 1
        print("phase", phase + 1)
    elif stage < len(STAGES) - 1:                 # 다음 스테이지 O?
        stage += 1
        phase = 0
        print("stage", stage + 1)
    else:                                         # 게임 끝
        print("clear")
        return stage, phase, [], "clear"

    return stage, phase, spawn_enemies(STAGES[stage][phase], images), "playing"