from pydantic import BaseModel

class TypeTask(BaseModel):
    TITLE: str
    note: str = 'Запишите вашу задачу'
    