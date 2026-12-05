from fastapi import FastAPI
from pydantic import BaseModel
from day8_db import init_db, save_rates, get_all_rates
from datetime import datetime

app = FastAPI()

class RateCreate(BaseModel):
    USD: float
    EUR: float
    CNY: float
    note: str = "Запишите вручную курсы валют"

@app.post("/rates")
def create_rates(rate: RateCreate):
    now = datetime.now()
    formatted_time = now.strftime("%Y,%m,%d %H,%M,%S")
    rates = {'timestamp': formatted_time, 'USD': rate.USD, 'EUR': rate.EUR, 'CNY': rate.CNY}
    init_db()
    save_rates(rates)
    return {'status': "saved", 'data': formatted_time}

@app.get("/history")
def get_history():
    all_rates = get_all_rates()
    return {"count": len(all_rates), "history": all_rates}

