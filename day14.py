from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session, sessionmaker, declarative_base
from sqlalchemy import Column, Integer, Float, String, create_engine
from pydantic import BaseModel
from datetime import datetime

DATABASE_URL = 'sqlite:///./day14_orm.db'
engine = create_engine(DATABASE_URL, connect_args={'check_same_thread':False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False,bind=engine)
Base = declarative_base()

class TypeRates(BaseModel):
    USD: float
    EUR: float
    CNY: float
    note: str = 'Запишите курсы валют'

class CurrencyRates(Base):
    __tablename__ = 'rates'
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(String)
    usd = Column(Float)
    eur = Column(Float)
    cny = Column(Float)

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

app = FastAPI()

@app.get('/history')
def get_history(db: Session = Depends(get_db)):
    return db.query(CurrencyRates).all()

@app.post('/rates')
def create_rate(rate: TypeRates, db: Session = Depends(get_db)):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    new_rate = CurrencyRates(timestamp=now, usd = rate.USD, eur = rate.EUR, cny = rate.CNY)
    db.add(new_rate)
    db.commit()
    db.refresh(new_rate)
    return new_rate

@app.delete('/rates/{rate_id}')
def delete_rate(rate_id:int, db: Session = Depends(get_db)):
    item = db.query(CurrencyRates).filter(CurrencyRates.id == rate_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail=f'Запись с ID {rate_id} не найдена')
    db.delete(item)
    db.commit()
    return {'status_code': 'delete', 'id': rate_id}