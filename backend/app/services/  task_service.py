from sqlmodel import Session, select
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate
from fastapi import HTTPException, status

class TaskService:
    @staticmethod
    def create_task(session: Session, task_data: TaskCreate, user_id: int):
        """Creates a new task tied to a specific user."""
        db_task = Task(**task_data.model_dump(), user_id=user_id)
        session.add(db_task)
        session.commit()
        session.refresh(db_task)
        return db_task

    @staticmethod
    def get_user_tasks(session: Session, user_id: int):
        """Retrieves all tasks belonging to a specific user."""
        statement = select(Task).where(Task.user_id == user_id)
        return session.exec(statement).all()

    @staticmethod
    def update_task(session: Session, task_id: int, task_data: TaskUpdate, user_id: int):
        """Updates a task if it belongs to the requesting user."""
        db_task = session.get(Task, task_id)
        if not db_task or db_task.user_id != user_id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, 
                detail="Task not found or unauthorized"
            )
        
        # Apply only provided updates
        update_data = task_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_task, key, value)
            
        session.add(db_task)
        session.commit()
        session.refresh(db_task)
        return db_task 