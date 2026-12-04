from fastapi import FastAPI
from day8_db import get_currency_rates, get_all_rates

app = FastAPI()
@app.get("/")
def status_server():
    return {"status": "ok", "service": "CurrencyAPI"}

@app.get("/rates")
def rates_list():
    currency_rates = get_currency_rates()
    if currency_rates is not None:
        return currency_rates
    return {"error": "Не удалось получить курс"}

@app.get("/history")
def history_list():
    all_rates = get_all_rates()
    return {"count": len(all_rates), "history": all_rates}

