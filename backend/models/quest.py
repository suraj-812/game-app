from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from bson import ObjectId

class Question(BaseModel):
    question: str
    options: List[str]
    correctAnswer: int
    xpReward: int = 20
    explanation: Optional[str] = None

class Quest(BaseModel):
    id: str
    title: str
    level: int
    pathId: str
    type: str  # webdev, aptitude, dsa, etc.
    description: Optional[str] = None
    questions: List[Question] = []
    isBoss: bool = False
    isAI: bool = False
    createdBy: Optional[str] = None
    createdAt: datetime = Field(default_factory=datetime.utcnow)
    updatedAt: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        populate_by_name = True