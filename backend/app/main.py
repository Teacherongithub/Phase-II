from datetime import datetime
from typing import Optional, List
from sqlmodel import SQLModel, Field

# User Model (Better Auth Integration)
class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True, unique=True)
    email: Optional[str] = None
    name: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

# Task Model (User-scoped)
class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    title: str = Field(max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

# Chat Schemas
class ChatMessage(SQLModel):
    message: str
    context: Optional[str] = None

class ChatResponse(SQLModel):
    response: str
    model: str = "gemini-1.5-flash"