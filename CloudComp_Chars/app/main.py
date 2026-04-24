from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database import create_db_and_tables, SessionLocal
from app.seed import seed_neverbeast_data

# Routers
from app.routers.Users import router as character_router
from app.routers.actors import router as actor_router
from app.routers.info import router as info_router


#Lifespan (startup + shutdown)
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("App starting...")

    create_db_and_tables()

    db = SessionLocal()
    try:
        seed_neverbeast_data(db)
    finally:
        db.close()

    yield

    print("App shutting down...")


#App instance
app = FastAPI(
    title="NeverBeast Fanbase API",
    description="API for characters, voice actors, and Pixie Hollow story data",
    lifespan=lifespan
)


#Register routers
app.include_router(character_router)
app.include_router(actor_router)
app.include_router(info_router)


#Root endpoint
@app.get("/")
def root():
    return {
        "message": "NeverBeast API is running",
        "endpoints": {
            "characters": "/characters/",
            "actors": "/actors/",
            "info": "/info/",
            "docs": "/docs"
        }
    }


#Health check
@app.get("/status")
def status():
    return {
        "status": "online",
        "universe": "Pixie Hollow"
    }


#Fix favicon 404
@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return {"message": "No favicon set"}