 # app/schemas/task.py (or app/models.py - name doesn't matter)
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

# This serves BOTH as your database model AND API schema
class Task(SQLModel, table=True):
    __tablename__ = "tasks"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(max_length=200)
    description: Optional[str] = None
    completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)

# If you need separate read/create schemas:
class TaskCreate(SQLModel):
    title: str
    description: Optional[str] = None

class TaskRead(SQLModel):
    id: int
    title: str
    completed: bool