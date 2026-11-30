import random
from config import SHOP_ITEMS, FAME_DISCOUNTS, GUNS
from reward import get_fame_rank


def random_shop(inventory):
    items = []

    for name in SHOP_ITEMS:
        if name in ("Schofield", "Ranger"):
            if any(gun["id"] == name for gun in inventory):
                continue

        items.append(name)

    return random.choice(items)


def get_shop_price(item, rank):
    discount = FAME_DISCOUNTS[rank]
    price = SHOP_ITEMS[item]["price"] + 50 * SHOP_ITEMS[item].get("purchased", 0)

    return price, int(price * (1 - discount))


def buy_item(item, price, player_record, inventory):
    if player_record["money"] < price:
        return False

    if item in ("Schofield", "Ranger"):
        inventory.append({
            "id": item,
            "ammo": GUNS[item]["max_ammo"],
            "upgrade": SHOP_ITEMS["gun_upgrade"]["purchased"]
        })

    else:
        SHOP_ITEMS[item]["purchased"] += 1

    player_record["money"] -= price

    return True


def upgrade(item, inventory, max_hp):
    if item == "gun_upgrade":
        for gun in inventory:
            gun["upgrade"] += 1

    elif item == "armor_upgrade":
        max_hp += 20

    return max_hp