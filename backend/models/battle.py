from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from bson import ObjectId

class BattleQuestion(BaseModel):
    question: str
    options: list[str]
    correctAnswer: int
    subject: str
    topic: Optional[str] = None
    difficulty: str = "medium"
    
class Battle(BaseModel):
    inviteCode: str
    type: str = "1v1"
    category: str
    status: str = "waiting"  # waiting, active, finished, cancelled
    creator: str
    opponent: Optional[str] = None
    creatorScore: int = 0
    opponentScore: int = 0
    winner: Optional[str] = None
    winnerId: Optional[str] = None
    questions: list = []
    startedAt: Optional[datetime] = None
    endedAt: Optional[datetime] = None
    createdAt: datetime = Field(default_factory=datetime.utcnow)
    updatedAt: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        populate_by_name = True