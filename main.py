from fastapi import FastAPI
from contextlib import asynccontextmanager
from routes.users import user_router
from routes.events import event_router
from beanie import init_beanie
from motor.motor_asyncio import AsyncIOMotorClient
from models.events import Event
from models.user import User
import uvicorn

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: инициализация Beanie
    print("🚀 Initializing Beanie with MongoDB...")
    
    # Подключение к MongoDB
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    database = client.planner
    
    # Инициализация Beanie
    await init_beanie(
        database=database,
        document_models=[Event, User]
    )
    
    print("✅ Beanie initialized successfully!")
    print(f"✅ Database: {database.name}")
    print(f"✅ Models: {[Event.__name__, User.__name__]}")
    
    yield
    
    # Shutdown
    client.close()
    print("👋 MongoDB connection closed")

app = FastAPI(lifespan=lifespan)

# Register routes
app.include_router(user_router, prefix="/user")
app.include_router(event_router, prefix="/event")

@app.get("/")
async def root():
    return {
        "message": "Event Planner API",
        "status": "running",
        "database": "MongoDB with Beanie ODM"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8080, reload=True)