from pydantic import BaseModel

class TaskCreate(BaseModel):
    title : str

class TaskResponse(BaseModel):
    id : int
    title : str
    is_done : bool
    owner_id : int
    class Config:
        from_attributes=True

class UserCreate(BaseModel):
    user_name : str

class UserResponse(BaseModel):
    id : int
    user_name : str
    class Config:
        from_attributes=True

class UserWithTask(UserResponse):
    tasks: list[TaskResponse] = []
    