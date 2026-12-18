from database import engine, Base, get_db
from models import User, Task
from schemas import UserCreate, UserResponse, TaskCreate, TaskResponse
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import Optional


Base.metadata.create_all(bind=engine)
app = FastAPI()

@app.post('/users', response_model = UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = User(user_name=user.user_name)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post('/users/{user_id}/tasks', response_model = TaskResponse)
def create_task(user_id: int, task: TaskCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail=f'Пользователь с ID {user_id} не найден')
    new_task = Task(title=task.title, owner_id=user_id)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

@app.get('/users/{user_id}/tasks', response_model = list[TaskResponse])
def get_user_task(user_id:int, db:Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail=f'Пользователь с ID {user_id} не найден')
    return user.tasks