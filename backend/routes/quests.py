# Placeholder for quest routes - will be implemented
from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def get_quests():
    return {"message": "Quests endpoint"}