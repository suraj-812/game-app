from datetime import datetime, timedelta

REFILL_RATE_MS = 5 * 60 * 1000  # 5 minutes in milliseconds

def calculate_energy_refill(user: dict) -> dict:
    """Calculate and update user energy based on refill time"""
    if user["energy"] >= user["maxEnergy"]:
        user["energyRefillAt"] = None
        return user
    
    if not user.get("energyRefillAt"):
        refill_time = datetime.utcnow() + timedelta(milliseconds=REFILL_RATE_MS)
        user["energyRefillAt"] = refill_time.isoformat()
        return user
    
    now = datetime.utcnow()
    refill_at = datetime.fromisoformat(user["energyRefillAt"].replace("Z", "+00:00"))
    
    while now >= refill_at and user["energy"] < user["maxEnergy"]:
        user["energy"] += 1
        refill_at = refill_at + timedelta(milliseconds=REFILL_RATE_MS)
    
    if user["energy"] >= user["maxEnergy"]:
        user["energyRefillAt"] = None
    else:
        user["energyRefillAt"] = refill_at.isoformat()
    
    return user

def to_public_user(user: dict) -> dict:
    """Remove sensitive fields from user object"""
    public_user = user.copy()
    public_user.pop("password", None)
    return public_user