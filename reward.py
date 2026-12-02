from config import FAME_REWARDS, BOUNTY_MULT, FAME_RANKS


def update_record(player_record, stage_record):
    # 현상금 및 명성
    money, fame = calculate_reward(stage_record)
    player_record["money"] += money
    player_record["fame"] += fame
    player_record["total_bounty"] += money

    # mob 처치 기록
    player_record["kills"] += stage_record["bodyshot"] + stage_record["headshot"]
    player_record["captures"] += stage_record["disarmed"]

    # boss 처치 기록
    if stage_record["boss_kill_type"] == "disarmed":
        player_record["captures"] += 1
    elif stage_record["boss_kill_type"] in ("bodyshot", "headshot"):
        player_record["kills"] += 1

    # 발사 및 명중 기록
    player_record["total_shots"] += stage_record["total_shots"]
    player_record["hit_shots"] += stage_record["hit_shots"]

    return money, fame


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


def get_fame_rank(fame):
    for threshold, rank in FAME_RANKS:
        if fame >= threshold:
            return rank