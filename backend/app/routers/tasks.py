from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List

# Import our database and authentication tools
from app.database import get_session
from app.middleware.auth_middleware import get_current_user
from app.models.task import Task

# Create the router instance
router = APIRouter()

@router.get("/{user_id}", response_model=List[Task])
async def get_tasks(
    user_id: str, 
    current_user_id: str = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Fetch all tasks for a specific user, ensuring they own the data.
    """
    # YOUR SECURITY CHECK: Now correctly placed inside the function
    if user_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Cannot access other users' tasks"
        )
    
    # Database logic to fetch the tasks
    statement = select(Task).where(Task.user_id == int(user_id))
    results = session.exec(statement)
    tasks = results.all()
    
    return tasks

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_task(
    task_data: Task,
    current_user_id: str = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Create a new task for the authenticated user.
    """
    # Force the task to belong to the logged-in user
    task_data.user_id = int(current_user_id)
    
    session.add(task_data)
    session.commit()
    session.refresh(task_data)
    return task_data