# Placeholder for friends routes
from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def get_friends():
    return {"message": "Friends endpoint"}