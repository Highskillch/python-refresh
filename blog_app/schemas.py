from pydantic import BaseModel

class PostCreate(BaseModel):
    title : str
    content : str

class PostResponse(BaseModel):
    id : int
    title: str
    content: str
    owner_id: int
    class Config:
        from_attributes=True

class AuthorCreate(BaseModel):
    name:str

class AuthorResponse(BaseModel):
    id:int
    name:str
    class Config:
        from_attributes=True

class AuthorWithPosts(AuthorResponse):
    posts : list[PostResponse] = []