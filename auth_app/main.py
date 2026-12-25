from database import engine, Base, get_db
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm
from schemas import UserCreate, UserResponse, Token
from models import User
from security import hash_password, verify_password, create_access_token, decode_access_token, get_current_user
from sqlalchemy.orm import Session
from routers import task



Base.metadata.create_all(bind = engine)
app = FastAPI()
app.include_router(task.router)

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

@app.post('/login', response_model=Token)
def login_user(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    ver_login = db.query(User).filter(User.username == form_data.username).first()
    if ver_login is None or not verify_password(form_data.password, ver_login.hashed_password):
        raise HTTPException(status_code =401, detail='Неверный логин или пароль')
    token = create_access_token(data={'sub': ver_login.username})
    return {'access_token': token, 'token_type': 'bearer'}

@app.get('/me', response_model=UserResponse)
def access_token(current_user: User = Depends(get_current_user)):
    return current_user

