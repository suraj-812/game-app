import random
from datetime import datetime, timedelta

def today_str() -> str:
    """Get today's date as ISO string"""
    return datetime.utcnow().date().isoformat()

def yesterday_str() -> str:
    """Get yesterday's date as ISO string"""
    return (datetime.utcnow().date() - timedelta(days=1)).isoformat()

def shuffle_array(arr: list) -> list:
    """Fisher-Yates shuffle"""
    shuffled = arr.copy()
    for i in range(len(shuffled) - 1, 0, -1):
        j = random.randint(0, i)
        shuffled[i], shuffled[j] = shuffled[j], shuffled[i]
    return shuffled

def generate_code(length: int = 6) -> str:
    """Generate random code"""
    import secrets
    return secrets.token_hex(length // 2).upper()