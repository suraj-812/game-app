BADGES = [
    {"id": "streak_3", "name": "Persistent", "icon": "Flame", "condition": lambda u: u.get("streak", 0) >= 3},
    {"id": "streak_7", "name": "Dedicated", "icon": "Zap", "condition": lambda u: u.get("streak", 0) >= 7},
    {"id": "streak_30", "name": "Legend", "icon": "Crown", "condition": lambda u: u.get("streak", 0) >= 30},
    {"id": "xp_1000", "name": "Rising Star", "icon": "Star", "condition": lambda u: u.get("xp", 0) >= 1000},
    {"id": "xp_5000", "name": "Champion", "icon": "Trophy", "condition": lambda u: u.get("xp", 0) >= 5000},
    {"id": "battles_10", "name": "Battle Master", "icon": "Swords", "condition": lambda u: u.get("battlesWon", 0) >= 10},
    {"id": "quests_10", "name": "Quest Slayer", "icon": "Map", "condition": lambda u: u.get("totalQuestsCompleted", 0) >= 10},
]

def check_new_badges(user: dict) -> list:
    """Check if user has earned any new badges"""
    earned = user.get("earnedBadges", [])
    new_badges = []
    
    for badge in BADGES:
        if badge["id"] not in earned and badge["condition"](user):
            earned.append(badge["id"])
            new_badges.append(badge)
    
    user["earnedBadges"] = earned
    return new_badges