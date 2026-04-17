from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from bson import ObjectId

class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid ObjectId")
        return ObjectId(v)

    @classmethod
    def __modify_schema__(cls, field_schema):
        field_schema.update(type="string")

class User(BaseModel):
    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    username: str
    email: str
    password: str
    avatarId: Optional[str] = None
    
    # Gamification
    xp: int = 0
    coins: int = 0
    totalCoins: int = 0
    level: int = 1
    
    # RPG Systems
    energy: int = 10
    maxEnergy: int = 10
    energyRefillAt: Optional[str] = None
    
    # Streak
    streak: int = 1
    lastActiveDate: Optional[str] = None
    longestStreak: int = 1
    
    # Quests & progress
    completedQuests: List[str] = []
    totalQuestsCompleted: int = 0
    perfectAnswers: int = 0
    weeklyXp: List[int] = [0, 0, 0, 0, 0, 0, 0]
    
    # Badges & Social
    earnedBadges: List[str] = []
    friends: List[str] = []
    
    # Battle stats
    battlesWon: int = 0
    battlesLost: int = 0
    
    createdAt: datetime = Field(default_factory=datetime.utcnow)
    updatedAt: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

class UserPublic(BaseModel):
    id: str = Field(alias="_id")
    username: str
    email: str
    avatarId: Optional[str]
    xp: int
    coins: int
    totalCoins: int
    level: int
    energy: int
    maxEnergy: int
    energyRefillAt: Optional[str]
    streak: int
    lastActiveDate: Optional[str]
    longestStreak: int
    completedQuests: List[str]
    totalQuestsCompleted: int
    perfectAnswers: int
    weeklyXp: List[int]
    earnedBadges: List[str]
    friends: List[str]
    battlesWon: int = 0
    battlesLost: int = 0
    
    class Config:
        populate_by_name = True