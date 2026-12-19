from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db 
from schemas import TaskCreate, TaskResponse
from models import Task, User

router=APIRouter(prefix='/tasks', tags=['Task'])


@router.post('/users/{user_id}', response_model = TaskResponse)
def create_task(user_id: int, task: TaskCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail=f'Пользователь с ID {user_id} не найден')
    new_task = Task(title=task.title, owner_id=user_id)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

@router.get('/users/{user_id}', response_model = list[TaskResponse])
def get_user_task(user_id:int, db:Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail=f'Пользователь с ID {user_id} не найден')
    return user.tasks

@router.put('/{task_id}/done', response_model = TaskResponse)
def update_task(task_id:int, db: Session = Depends(get_db)):
    item = db.query(Task).filter(Task.id == task_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail =f'Задача с ID {task_id} не найдена')
    item.is_done=True
    db.commit()
    db.refresh(item)
    return item
