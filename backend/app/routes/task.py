from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from typing import List
from db import get_db
from models import Task

router = APIRouter()

# CREATE: Add a new task (matches your App.jsx POST call)
@router.post("/tasks", response_model=Task)
def create_task(task: Task, session: Session = Depends(get_db)):
    session.add(task)
    session.commit()
    session.refresh(task)
    return task

# READ: Get all tasks (matches your App.jsx GET call)
@router.get("/tasks", response_model=List[Task])
def read_tasks(session: Session = Depends(get_db)):
    # FIXED: .execute().scalars().all() is the safe way to fetch 
    # when using SQLModel with certain database configurations
    statement = select(Task)
    results = session.execute(statement)
    tasks = results.scalars().all()
    return tasks

# UPDATE: Allows "Toggle Completion" (Cross-out) to work
@router.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, updated_task: Task, session: Session = Depends(get_db)):
    db_task = session.get(Task, task_id)
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    # Extract the data sent from the frontend
    task_data = updated_task.dict(exclude_unset=True)
    for key, value in task_data.items():
        setattr(db_task, key, value)
        
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

# DELETE: Allows the Trash icon to work
@router.delete("/tasks/{task_id}")
def delete_task(task_id: int, session: Session = Depends(get_db)):
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    session.delete(task)
    session.commit()
    return {"ok": True}