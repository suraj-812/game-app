from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class FriendRequest(BaseModel):
    senderId: str
    receiverId: str
    status: str = "pending"  # pending, accepted, rejected
    createdAt: datetime = Field(default_factory=datetime.utcnow)
    updatedAt: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        populate_by_name = True

class Match(BaseModel):
    room: str
    player1: str
    player2: str
    player1Score: int
    player2Score: int
    player1Time: int
    player2Time: int
    winner: Optional[str] = None
    questions: list = []
    createdAt: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        populate_by_name = True