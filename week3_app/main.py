from database import engine, get_db, Base
from models import CurrencyRate
from schemas import TypeRates
from sqlalchemy.orm import Session
from fastapi import Depends, FastAPI, HTTPException
from datetime import datetime


Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get('/history')
def get_history(db: Session = Depends(get_db)):
    return db.query(CurrencyRate).all()

@app.post('/rates')
def create_rate(rate: TypeRates, db: Session = Depends(get_db)):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    new_rate = CurrencyRate(timestamp=now, usd = rate.USD, eur = rate.EUR, cny = rate.CNY)
    db.add(new_rate)
    db.commit()
    db.refresh(new_rate)
    return new_rate

@app.delete('/rates/{rate_id}')
def delete_rate(rate_id:int, db:Session=Depends(get_db)):
    item = db.query(CurrencyRate).filter(CurrencyRate.id == rate_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail =f'Запись с ID {rate_id} не найдена')
    db.delete(item)
    db.commit()
    return {'status': 'delete', 'id': rate_id}

@app.put('/rates/{rate_id}')
def update_rate(rate_id:int, rate: TypeRates, db:Session=Depends(get_db)):
    update_item = db.query(CurrencyRate).filter(CurrencyRate.id == rate_id).first()
    if update_item is None:
        raise HTTPException(status_code=404, detail=f'Запись с ID {rate_id} не найдена')
    update_item.usd = rate.USD
    update_item.eur = rate.EUR
    update_item.cny = rate.CNY
    db.commit()
    db.refresh(update_item)
    return update_item