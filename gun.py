from config import GUNS


def switch_gun(holding, inventory_size, just_pressed, reload_timer):
    if inventory_size <= 1:
        return holding, reload_timer
        
    if "left" in just_pressed:
        holding = (holding - 1) % inventory_size
        reload_timer = 0
        print("총 교체", holding)
    elif "right" in just_pressed:
        holding = (holding + 1) % inventory_size
        reload_timer = 0
        print("총 교체", holding)

    return holding, reload_timer


def reload_gun(current_gun, reload_timer, dt):
    gun = GUNS[current_gun["id"]]

    if current_gun["ammo"] >= gun["max_ammo"]:
        return 0

    reload_timer += dt

    if reload_timer >= gun["reload_time"]:
        if current_gun["id"] == "Schofield":
            current_gun["ammo"] = gun["max_ammo"]
            print("일괄 장전")
        else:
            current_gun["ammo"] += 1
            print("장전")

        return 0

    return reload_timer


def can_fire(fire_pressed, fire_cooldown, ammo, is_in_cover):
    if is_in_cover or fire_cooldown > 0:
        return False

    if ammo <= 0:
        return False

    return fire_pressed