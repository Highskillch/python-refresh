from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db 
from schemas import UserCreate, UserResponse, UserWithTask
from models import User

router=APIRouter(prefix='/users', tags=['Users'])
@router.post('/', response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = User(user_name=user.user_name)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get('/{user_id}', response_model=UserWithTask)
def see_user_task(user_id:int, db:Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail=f'Пользователь с ID {user_id} не найден')
    return user


