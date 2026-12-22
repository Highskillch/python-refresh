from database import engine, Base, get_db
from fastapi import FastAPI, HTTPException, Depends
from schemas import UserCreate, UserResponse
from models import User
from security import hash_password, verify_password
from sqlalchemy.orm import Session

Base.metadata.create_all(bind = engine)
app = FastAPI()

@app.post('/register', response_model=UserResponse)
def create_user(user:UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.username == user.username).first()
    if existing is not None:
        raise HTTPException(status_code =400, detail=f'USERNAME {user.username} уже занят')
    hashed = hash_password(user.password)
    new_user = User(username = user.username, hashed_password = hashed)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post('/login')
def login_user(user: UserCreate, db: Session = Depends(get_db)):
    ver_login = db.query(User).filter(User.username == user.username).first()
    if ver_login is None or not verify_password(user.password, ver_login.hashed_password):
        raise HTTPException(status_code =401, detail='Неверный логин или пароль')
    return {'status': 'ok', 'message':f'Добро пожаловать, {ver_login.username}!'}
