import math

def calc_level(xp: int) -> int:
    """Calculate level from XP using formula"""
    if xp < 100:
        return 1
    return math.floor(math.sqrt(xp / 100)) + 1

def calc_xp_to_next(level: int) -> int:
    """Calculate XP needed for next level"""
    next_level = level + 1
    xp_for_next = (next_level - 1) ** 2 * 100
    return xp_for_next

def calc_level_progress(xp: int, level: int) -> float:
    """Calculate progress percentage towards next level"""
    current_level_xp = (level - 1) ** 2 * 100
    next_level_xp = level ** 2 * 100
    xp_in_level = xp - current_level_xp
    xp_needed = next_level_xp - current_level_xp
    if xp_needed == 0:
        return 100.0
    progress = (xp_in_level / xp_needed) * 100
    return max(0, min(100, progress))