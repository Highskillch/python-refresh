from fastapi import FastAPI, HTTPException, Depends
from database import engine, Base, get_db
from sqlalchemy.orm import Session
from models import Task
from schemas import TypeTask, TaskResponse
from typing import Optional

Base.metadata.create_all(bind=engine)
app = FastAPI()

@app.get('/tasks', response_model = list[TaskResponse])
def get_tasks(is_done: Optional[bool] = None ,db:Session = Depends(get_db)):
    query = db.query(Task)
    if is_done is not None:
        query = query.filter(Task.is_done == is_done)
    return query.all()

@app.post('/tasks', response_model = TaskResponse)
def create_task(task:TypeTask, db:Session = Depends(get_db)):
    new_task = Task(title = task.TITLE)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

@app.put('/tasks/{task_id}/done', response_model = TaskResponse)
def update_task(task_id:int, db: Session = Depends(get_db)):
    item = db.query(Task).filter(Task.id == task_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail =f'Задача с ID {task_id} не найдена')
    item.is_done=True
    db.commit()
    db.refresh(item)
    return item

@app.delete('/tasks/{task_id}')
def delete_task(task_id:int, db: Session = Depends(get_db)):
    delete_item = db.query(Task).filter(Task.id == task_id).first()
    if delete_item is None:
        raise HTTPException(status_code=404, detail =f'Задача с ID {task_id} не найдена')
    db.delete(delete_item)
    db.commit()
    return {'status':'deleted','id': task_id}

@app.delete('/tasks')
def clear_complete_task(db: Session = Depends(get_db)):
    delete_count = db.query(Task).filter(Task.is_done == True).delete()
    db.commit()
    return {'deleted_completed': delete_count}
