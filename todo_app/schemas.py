from pydantic import BaseModel

class TypeTask(BaseModel):
    TITLE: str

class TaskResponse(BaseModel):
    id: int
    title: str
    is_done: bool

    class Config:
        from_atributes = True
    