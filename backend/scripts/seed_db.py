#!/usr/bin/env python3
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path

ROOT_DIR = Path(__file__).parent.parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ.get('DB_NAME', 'levelup_learning')]

SAMPLE_QUESTS = [
    {
        "id": "webdev_1",
        "title": "HTML Basics",
        "level": 1,
        "pathId": "webdev",
        "type": "webdev",
        "description": "Learn the fundamentals of HTML",
        "isBoss": False,
        "isAI": False,
        "questions": [
            {
                "question": "What does HTML stand for?",
                "options": ["Hyper Text Markup Language", "High Tech Modern Language", "Home Tool Markup Language", "Hyperlinks and Text Markup Language"],
                "correctAnswer": 0,
                "xpReward": 20,
                "explanation": "HTML stands for Hyper Text Markup Language, the standard markup language for web pages."
            },
            {
                "question": "Which HTML tag is used for the largest heading?",
                "options": ["<h6>", "<heading>", "<h1>", "<head>"],
                "correctAnswer": 2,
                "xpReward": 20,
                "explanation": "<h1> is used for the largest heading in HTML."
            },
            {
                "question": "What is the correct HTML element for inserting a line break?",
                "options": ["<break>", "<br>", "<lb>", "<newline>"],
                "correctAnswer": 1,
                "xpReward": 20,
                "explanation": "<br> is the self-closing tag used for line breaks in HTML."
            }
        ]
    },
    {
        "id": "dsa_1",
        "title": "Arrays & Loops",
        "level": 1,
        "pathId": "dsa",
        "type": "dsa",
        "description": "Master array operations",
        "isBoss": False,
        "isAI": False,
        "questions": [
            {
                "question": "What is the time complexity of accessing an element in an array by index?",
                "options": ["O(n)", "O(log n)", "O(1)", "O(n^2)"],
                "correctAnswer": 2,
                "xpReward": 20,
                "explanation": "Array access by index is O(1) - constant time, as elements are stored contiguously in memory."
            },
            {
                "question": "Which data structure uses LIFO (Last In First Out)?",
                "options": ["Queue", "Array", "Stack", "Linked List"],
                "correctAnswer": 2,
                "xpReward": 20,
                "explanation": "A Stack follows LIFO principle - the last element added is the first one removed."
            }
        ]
    },
    {
        "id": "math_1",
        "title": "Algebra Fundamentals",
        "level": 1,
        "pathId": "mathematics",
        "type": "mathematics",
        "description": "Basic algebra concepts",
        "isBoss": False,
        "isAI": False,
        "questions": [
            {
                "question": "What is the value of x in: 2x + 5 = 15?",
                "options": ["5", "10", "7.5", "20"],
                "correctAnswer": 0,
                "xpReward": 20,
                "explanation": "Solving: 2x = 15 - 5 = 10, therefore x = 5"
            }
        ]
    },
    {
        "id": "ai_1",
        "title": "AI Basics",
        "level": 1,
        "pathId": "agenticai",
        "type": "agenticai",
        "description": "Introduction to Agentic AI",
        "isBoss": False,
        "isAI": False,
        "questions": [
            {
                "question": "What does LLM stand for?",
                "options": ["Large Language Model", "Linear Learning Machine", "Logical Language Method", "Limited Language Module"],
                "correctAnswer": 0,
                "xpReward": 20,
                "explanation": "LLM stands for Large Language Model, like GPT or Gemini."
            }
        ]
    }
]

BATTLE_QUESTIONS = [
    {
        "question": "Which programming language is known for web development?",
        "options": ["Python", "JavaScript", "C++", "Java"],
        "correctAnswer": 1,
        "subject": "DSA",
        "topic": "General",
        "difficulty": "easy"
    },
    {
        "question": "What is 5 + 3 * 2?",
        "options": ["16", "11", "13", "10"],
        "correctAnswer": 1,
        "subject": "Mathematics",
        "topic": "Arithmetic",
        "difficulty": "easy"
    },
    {
        "question": "What does AI stand for?",
        "options": ["Automated Intelligence", "Artificial Intelligence", "Advanced Integration", "Algorithmic Interface"],
        "correctAnswer": 1,
        "subject": "Agentic AI",
        "topic": "Basics",
        "difficulty": "easy"
    }
]

async def seed_database():
    print("Seeding database...")
    
    # Clear existing data
    await db.quests.delete_many({})
    await db.battle_questions.delete_many({})
    
    # Insert quests
    if SAMPLE_QUESTS:
        await db.quests.insert_many(SAMPLE_QUESTS)
        print(f"Inserted {len(SAMPLE_QUESTS)} quests")
    
    # Insert battle questions
    if BATTLE_QUESTIONS:
        await db.battle_questions.insert_many(BATTLE_QUESTIONS)
        print(f"Inserted {len(BATTLE_QUESTIONS)} battle questions")
    
    print("Database seeded successfully!")

if __name__ == "__main__":
    asyncio.run(seed_database())