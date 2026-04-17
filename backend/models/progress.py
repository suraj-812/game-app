from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime

class ShuffledQuestion(BaseModel):
    originalIndex: int
    question: str
    options: List[str]
    correctAnswerIndex: int

class Answer(BaseModel):
    questionIndex: int
    selectedOption: int

class Progress(BaseModel):
    userId: str
    questId: str
    answers: List[Answer] = []
    shuffledQuestions: List[ShuffledQuestion] = []
    currentQuestionIndex: int = 0
    percentage: int = 0
    isCompleted: bool = False
    createdAt: datetime = Field(default_factory=datetime.utcnow)
    updatedAt: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        populate_by_name = True