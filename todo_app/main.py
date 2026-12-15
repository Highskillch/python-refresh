from fastapi import FastAPI, HTTPException, Depends
from database import engine, Base, get_db
from sqlalchemy.orm import Session
from models import Task
from schemas import TypeTask

Base.metadata.create_all(bind=engine)
app = FastAPI()

@app.get('/tasks')
def get_tasks(db:Session = Depends(get_db)):
    db.query(Task).all()
    return db.query(Task).all()

@app.post('/tasks')
def create_task(task:TypeTask, db:Session = Depends(get_db)):
    new_task = Task(title = task.TITLE)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

@app.put('/tasks/{task_id}/done')
def update_task(task_id:int, db: Session = Depends(get_db)):
    item = db.query(Task).filter(Task.id == task_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail =f'Задача с ID {task_id} не найдена')
    item.is_done=True
    db.commit()
    db.refresh(item)
    return item

@app.delete('/task/{task_id}')
def delete_task(task_id:int, db: Session = Depends(get_db)):
    delete_item = db.query(Task).filter(Task.id == task_id).first()
    if delete_item is None:
        raise HTTPException(status_code=404, detail =f'Задача с ID {task_id} не найдена')
    db.delete(delete_item)
    db.commit()
    return {'status':'deleted','id': task_id}