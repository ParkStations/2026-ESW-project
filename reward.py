from config import FAME_REWARDS, BOUNTY_MULT, FAME_RANKS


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