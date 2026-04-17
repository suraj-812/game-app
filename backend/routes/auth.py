from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from bson import ObjectId
from utils.auth import hash_password, verify_password, create_access_token, get_current_user
from utils.energy import calculate_energy_refill, to_public_user
from utils.helpers import today_str, yesterday_str
from utils.badge_engine import check_new_badges
import server

router = APIRouter()

class RegisterRequest(BaseModel):
    username: str
    email: str
    password: str

class LoginRequest(BaseModel):
    username: str
    password: str

class AvatarUpdate(BaseModel):
    avatarId: str

@router.post("/register")
async def register(data: RegisterRequest):
    # Check if username exists
    existing_user = await server.db.users.find_one({"username": data.username})
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already taken")
    
    # Check if email exists
    existing_email = await server.db.users.find_one({"email": data.email})
    if existing_email:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Create new user
    user_data = {
        "username": data.username,
        "email": data.email,
        "password": hash_password(data.password),
        "avatarId": None,
        "xp": 0,
        "coins": 0,
        "totalCoins": 0,
        "level": 1,
        "energy": 10,
        "maxEnergy": 10,
        "energyRefillAt": None,
        "streak": 1,
        "lastActiveDate": today_str(),
        "longestStreak": 1,
        "completedQuests": [],
        "totalQuestsCompleted": 0,
        "perfectAnswers": 0,
        "weeklyXp": [0, 0, 0, 0, 0, 0, 0],
        "earnedBadges": [],
        "friends": [],
        "battlesWon": 0,
        "battlesLost": 0,
    }
    
    result = await server.db.users.insert_one(user_data)
    user_data["_id"] = str(result.inserted_id)
    
    token = create_access_token({"id": str(result.inserted_id)})
    
    return {"user": to_public_user(user_data), "token": token}

@router.post("/login")
async def login(data: LoginRequest):
    # Find user
    user = await server.db.users.find_one({"username": data.username})
    if not user:
        raise HTTPException(status_code=400, detail="Invalid username or password")
    
    # Verify password
    if not verify_password(data.password, user["password"]):
        raise HTTPException(status_code=400, detail="Invalid username or password")
    
    # Update streak
    today = today_str()
    yest = yesterday_str()
    
    if user.get("lastActiveDate") == yest:
        user["streak"] = user.get("streak", 1) + 1
        if user["streak"] > user.get("longestStreak", 1):
            user["longestStreak"] = user["streak"]
    elif user.get("lastActiveDate") != today:
        user["streak"] = 1
    
    user["lastActiveDate"] = today
    
    # Calculate energy refill
    user = calculate_energy_refill(user)
    
    # Check badges
    check_new_badges(user)
    
    # Update user
    await server.db.users.update_one(
        {"_id": user["_id"]},
        {"$set": user}
    )
    
    user["_id"] = str(user["_id"])
    token = create_access_token({"id": user["_id"]})
    
    return {"user": to_public_user(user), "token": token}

@router.get("/me")
async def get_me(current_user: dict = Depends(get_current_user)):
    # Calculate energy
    user = await server.db.users.find_one({"_id": ObjectId(current_user["_id"])})
    user = calculate_energy_refill(user)
    
    # Update in DB
    await server.db.users.update_one(
        {"_id": ObjectId(user["_id"])},
        {"$set": user}
    )
    
    user["_id"] = str(user["_id"])
    return to_public_user(user)

@router.patch("/avatar")
async def update_avatar(data: AvatarUpdate, current_user: dict = Depends(get_current_user)):
    await server.db.users.update_one(
        {"_id": ObjectId(current_user["_id"])},
        {"$set": {"avatarId": data.avatarId}}
    )
    
    user = await server.db.users.find_one({"_id": ObjectId(current_user["_id"])})
    user["_id"] = str(user["_id"])
    return to_public_user(user)

@router.post("/refill")
async def refill_energy(current_user: dict = Depends(get_current_user)):
    user = await server.db.users.find_one({"_id": ObjectId(current_user["_id"])})
    
    REFILL_COST = 10
    
    if user["energy"] >= 10:
        raise HTTPException(status_code=400, detail="Your stamina is already at its peak! 🛡️")
    
    if user["coins"] < REFILL_COST:
        # Pity refill
        await server.db.users.update_one(
            {"_id": user["_id"]},
            {"$set": {"energy": 10}}
        )
        user["energy"] = 10
        return {
            "message": "The Innkeeper takes pity on you. Rest well, hero! 🏮",
            "user": to_public_user(user)
        }
    
    # Deduct coins and refill
    await server.db.users.update_one(
        {"_id": user["_id"]},
        {"$set": {"energy": 10, "coins": user["coins"] - REFILL_COST}}
    )
    
    user["energy"] = 10
    user["coins"] -= REFILL_COST
    user["_id"] = str(user["_id"])
    
    return {
        "message": "Zzz... You feel refreshed! Stamina restored. ⚡",
        "user": to_public_user(user)
    }