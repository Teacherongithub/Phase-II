from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

# We import the 'router' variable directly from the tasks file 
# to avoid the AttributeError naming conflict.
from app.routers.tasks import router as tasks_router

from app.database import engine
from sqlmodel import SQLModel

# Lifecycle manager to handle database table creation on start
@asynccontextmanager
async def lifespan(app: FastAPI):
    # This ensures your Neon 'tasks' table is ready
    SQLModel.metadata.create_all(engine)
    yield

app = FastAPI(
    title="hackathon-todo API",
    version="1.0.0",
    description="Task management API (Authenticated endpoints bypassed for local test)",
    lifespan=lifespan
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# We include 'tasks_router' which we imported directly above
app.include_router(tasks_router, prefix="/api", tags=["tasks"])

@app.get("/")
async def root():
    return {"message": "hackathon-todo API is running"}