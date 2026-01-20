from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import date
from ..database import SessionLocal
from ..models import Task
from ..auth import get_current_user

router = APIRouter(prefix="/insights", tags=["insights"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/summary")
def summary(db: Session = Depends(get_db), user=Depends(get_current_user)):
    tasks = db.query(Task).filter(Task.owner_id == user.id).all()

    total = len(tasks)
    completed = len([t for t in tasks if t.completed])
    overdue = len([
        t for t in tasks
        if not t.completed and t.due_date < date.today()
    ])

    return {
        "total_tasks": total,
        "completed_tasks": completed,
        "overdue_tasks": overdue,
        "completion_rate": completed / total if total else 0
    }
