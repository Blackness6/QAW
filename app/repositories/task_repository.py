from sqlalchemy.orm import Session

from app.models import Task


class TaskRepository:

    @staticmethod
    def create(db: Session, task: Task):
        db.add(task)
        db.commit()
        db.refresh(task)
        return task

    @staticmethod
    def get_all(db: Session):
        return db.query(Task).all()

    @staticmethod
    def get_by_status(db: Session, status: str):
        return db.query(Task).filter(
            Task.status == status
        ).all()

    @staticmethod
    def get_by_id(db: Session, task_id: int):
        return db.query(Task).filter(
            Task.id == task_id
        ).first()

    @staticmethod
    def delete(db: Session, task):
        db.delete(task)
        db.commit()