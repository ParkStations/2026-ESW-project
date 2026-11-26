from config import DOUBLE_TAP_TIME


def is_dash(moving, dash, just_pressed, now, last):
    if not moving:
        return False

    if dash:
        return True

    for k in ("w", "a", "s", "d"):
        if k in just_pressed:
            double_tap = (last["key"] == k and now - last["time"] <= DOUBLE_TAP_TIME)

            if double_tap:
                last["key"] = None
                last["time"] = 0
            else:
                last["key"] = k
                last["time"] = now

            return double_tap

    return False