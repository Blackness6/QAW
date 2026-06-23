from fastapi import HTTPException

from app.models import Task


class TaskService:

    @staticmethod
    def get_task_or_404(repo, db, task_id):
        task = repo.get_by_id(db, task_id)

        if not task:
            raise HTTPException(
                status_code=404,
                detail="Task not found"
            )

        return task

    @staticmethod
    def create_task(data):
        return Task(
            title=data.title,
            description=data.description,
            status="TODO"
        )