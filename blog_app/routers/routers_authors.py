from fastapi import Depends, APIRouter, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Author
from schemas import AuthorWithPosts, AuthorCreate, AuthorResponse

router = APIRouter(prefix = '/authors', tags = ['Authors'])

@router.post('/', response_model = AuthorResponse)
def create_author(author: AuthorCreate, db: Session = Depends(get_db)):
    new_author = Author(name = author.name)
    db.add(new_author)
    db.commit()
    db.refresh(new_author)
    return new_author

@router.get('/{author_id}', response_model = AuthorWithPosts)
def get_auther_posts(author_id: int, db: Session = Depends(get_db)):
    auther_post = db.query(Author).filter(Author.id == author_id).first()
    if auther_post is None:
        raise HTTPException(status_code=404, detail=f'Автор с ID {auther_id} не найден')
    return auther_post