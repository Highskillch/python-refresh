from fastapi import Depends, HTTPException, APIRouter
from sqlalchemy.orm import Session
from database import get_db
from schemas import PostResponse, PostCreate
from models import Post, Author

router = APIRouter(prefix = '/posts', tags=['Post'])

@router.post('/{author_id}', response_model = PostResponse)
def create_post(author_id: int, post: PostCreate, db: Session = Depends(get_db)):
    author = db.query(Author).filter(Author.id == author_id).first()
    if author is None:
        raise HTTPException(status_code=404, detail=f'Автор с ID {author_id} не найден')
    new_post = Post(title=post.title, content=post.content, owner_id = author_id)
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@router.delete('/{post_id}')
def delete_post(post_id : int, db: Session = Depends(get_db)):
    post = db.query(Post).filter(Post.id == post_id).first()
    if post is None:
        raise HTTPException(status_code=404, detail=f'Публикация с ID {post_id} не найдена')
    db.delete(post)
    db.commit()
    return {'status':'deleted', 'post_id': post_id}

