from config import MOB_TYPES


def spawn_enemies(current_phase, images):
    enemies = []
    i = 0

    mob_name, count  = current_phase["mobs"]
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
        }
        )

    return enemies