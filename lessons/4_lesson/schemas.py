from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime


# ---------- User ----------
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class UserOut(BaseModel):
    id: int
    username: str
    email: str
    created_at: datetime

    class Config:
        from_attributes = True


# ---------- Course ----------
class CourseCreate(BaseModel):
    title: str
    description: Optional[str] = None
    author_id: Optional[int] = None

class CourseUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None

class CourseOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    author_id: Optional[int]
    created_at: datetime

    class Config:
        from_attributes = True


# ---------- Task ----------
class TaskCreate(BaseModel):
    course_id: int
    title: str
    description: str
    difficulty: Optional[str] = "easy"

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    difficulty: Optional[str] = None

class TaskOut(BaseModel):
    id: int
    course_id: int
    title: str
    description: str
    difficulty: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


# ---------- TaskAttempt ----------
class TaskAttemptCreate(BaseModel):
    task_id: int
    user_id: int
    answer: str

class TaskAttemptOut(BaseModel):
    id: int
    task_id: int
    user_id: int
    answer: str
    result: Optional[str]
    recommendation: Optional[str]
    is_correct: bool
    created_at: datetime

    class Config:
        from_attributes = True