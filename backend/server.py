from fastapi import FastAPI, APIRouter, HTTPException, Depends, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
import os
import logging
from pathlib import Path
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import asyncio

# Load env
ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ.get('DB_NAME', 'levelup_learning')]

# Import routes (will be created)
from routes import auth, quests, battles, friends, leaderboard, profile

# Create app
app = FastAPI(title="LevelUp Learning API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Health check
@app.get("/health")
async def health_check():
    return {"status": "ok", "message": "LevelUp Learning API is alive ⚔️"}

# Create API router
api_router = APIRouter(prefix="/api")

# Include all route modules
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(quests.router, prefix="/quests", tags=["quests"])
api_router.include_router(battles.router, prefix="/battles", tags=["battles"])
api_router.include_router(friends.router, prefix="/friends", tags=["friends"])
api_router.include_router(leaderboard.router, prefix="/leaderboard", tags=["leaderboard"])
api_router.include_router(profile.router, prefix="/profile", tags=["profile"])

# Add router to app
app.include_router(api_router)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
