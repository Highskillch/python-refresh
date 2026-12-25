from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    class Config:
        from_attributes = True
        
class Token(BaseModel):
    access_token: str
    token_type: str
    
class TaskCreate(BaseModel):
    title : str

class TaskResponse(BaseModel):
    id: int
    title: str
    is_done: bool
    owner_id: int
    class Config:
        from_attributes=True
