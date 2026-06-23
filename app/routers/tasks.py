from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Task
from app.schemas import (
    TaskCreate,
    TaskUpdate,
    TaskResponse,
    TaskStatus
)

from app.repositories.task_repository import TaskRepository
from app.services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["Tasks"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post(
    "",
    response_model=TaskResponse
)
def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db)
):
    obj = TaskService.create_task(task)

    return TaskRepository.create(db, obj)


@router.get(
    "",
    response_model=list[TaskResponse]
)
def get_tasks(
    status: TaskStatus | None = None,
    db: Session = Depends(get_db)
):
    if status:
        return TaskRepository.get_by_status(
            db,
            status.value
        )

    return TaskRepository.get_all(db)


@router.get(
    "/{task_id}",
    response_model=TaskResponse
)
def get_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    return TaskService.get_task_or_404(
        TaskRepository,
        db,
        task_id
    )


@router.patch(
    "/{task_id}",
    response_model=TaskResponse
)
def update_task(
    task_id: int,
    payload: TaskUpdate,
    db: Session = Depends(get_db)
):
    task = TaskService.get_task_or_404(
        TaskRepository,
        db,
        task_id
    )

    for key, value in payload.model_dump(
        exclude_unset=True
    ).items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)

    return task


@router.delete("/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    task = TaskService.get_task_or_404(
        TaskRepository,
        db,
        task_id
    )

    TaskRepository.delete(db, task)

    return {"message": "Task deleted"}