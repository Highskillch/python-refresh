from fastapi import APIRouter, Depends, HTTPException
from security import get_current_user
from schemas import TaskCreate, TaskResponse
from models import User, Task
from database import get_db
from sqlalchemy.orm import Session

router = APIRouter(prefix = '/tasks', tags = ['Tasks'])

@router.post('/', response_model=TaskResponse)
def create_task(task: TaskCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    new_task = Task(title = task.title, owner_id = current_user.id)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

@router.get('/', response_model=list[TaskResponse])
def get_task(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.owner_id == current_user.id).all()
    return task

@router.delete('/{task_id}')
def delete_task(task_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id,Task.owner_id == current_user.id).first()
    if task is None:
        raise HTTPException(status_code =404, detail=f'Задача с ID {task_id} не найдена')
    db.delete(task)
    db.commit()
    return {'status': 'delete', 'task': task_id}
