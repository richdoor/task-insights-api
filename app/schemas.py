from datetime import date
from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    email: EmailStr

    class Config:
        from_attributes = True


class TaskCreate(BaseModel):
    title: str
    due_date: date


class TaskUpdate(BaseModel):
    title: str
    due_date: date
    completed: bool


class TaskOut(BaseModel):
    id: int
    title: str
    due_date: date
    completed: bool

    class Config:
        from_attributes = True
