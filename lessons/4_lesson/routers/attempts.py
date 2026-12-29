from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import TaskAttempt, Task, User
from schemas import TaskAttemptCreate, TaskAttemptOut

router = APIRouter(prefix="/api/attempts", tags=["attempts"])


@router.post("/", response_model=TaskAttemptOut, status_code=201)
def create_attempt(payload: TaskAttemptCreate, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == payload.task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    user = db.query(User).filter(User.id == payload.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    is_correct = len(payload.answer.strip()) > 0
    result_text = "Accepted" if is_correct else "Empty answer"
    recommendation = "Проверка выполнена без LLM (заглушка)."

    attempt = TaskAttempt(
        task_id=payload.task_id,
        user_id=payload.user_id,
        answer=payload.answer,
        result=result_text,
        recommendation=recommendation,
        is_correct=is_correct,
    )
    db.add(attempt)
    db.commit()
    db.refresh(attempt)
    return attempt


@router.get("/", response_model=list[TaskAttemptOut])
def list_attempts(
    task_id: int | None = None,
    user_id: int | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(TaskAttempt)
    if task_id is not None:
        query = query.filter(TaskAttempt.task_id == task_id)
    if user_id is not None:
        query = query.filter(TaskAttempt.user_id == user_id)
    return query.all()


@router.get("/{attempt_id}", response_model=TaskAttemptOut)
def get_attempt(attempt_id: int, db: Session = Depends(get_db)):
    attempt = db.query(TaskAttempt).filter(TaskAttempt.id == attempt_id).first()
    if not attempt:
        raise HTTPException(status_code=404, detail="Attempt not found")
    return attempt