import requests
from datetime import datetime
from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3


def init_db():
    with sqlite3.connect('day11.db') as conn:
        cursor = conn.cursor()
        cursor.execute("""CREATE TABLE IF NOT EXISTS day11_test (id INTEGER PRIMARY KEY AUTOINCREMENT, timestamp TEXT, usd REAL, eur REAL, cny REAL)""")
    conn.close()

def fetch_cbr_rates():
    try:
        url = 'https://www.cbr-xml-daily.ru/daily_json.js'
        respons = requests.get(url, timeout = 5)
        if respons.status_code == 200:
            val = respons.json()
            usd = val['Valute']['USD']['Value']
            eur = val['Valute']['EUR']['Value']
            cny = val['Valute']['CNY']['Value']
            now = datetime.now()
            formate_time = now.strftime('%Y/%m/%d %H/%M/%S')
            rates = {'timestamp': formate_time, 'USD': usd, 'EUR': eur, 'CNY': cny}
            return rates
        return None
    except requests.RequestException as error:
        print('Ошибка сети:', error)
        return None

def add_rates(rates):
    with sqlite3.connect('day11.db') as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO day11_test (timestamp, usd, eur, cny) VALUES (?,?,?,?)",(rates['timestamp'], rates['USD'], rates['EUR'], rates['CNY']))
    conn.close()

def get_rates():
    conn = sqlite3.connect('day11.db')
    cursor = conn.cursor()
    cursor.execute("""SELECT id, timestamp, usd, eur, cny FROM day11_test""")
    rows = cursor.fetchall()
    conn.commit()
    conn.close()
    return rows

def delete_rate(rate_id: int):
    conn =sqlite3.connect('day11.db')
    cursor = conn.cursor()
    cursor.execute("""DELETE FROM day11_test WHERE id = ?""",(rate_id,))
    conn.commit()
    conn.close()

app = FastAPI()
init_db()

class RateINSERT(BaseModel):
    USD: float
    EUR: float
    CNY: float
    note: str = "Запишите вручную курсы валют"

@app.get('/history')
def get_history():
    all_rates = get_rates()
    return {'count': len(all_rates), 'history': all_rates}

@app.post('/rates')
def create_rates(rate: RateINSERT):
    now = datetime.now()
    formate_time = now.strftime("%Y/%m/%d %H/%M/%S")
    rates = {'timestamp': formate_time, 'USD': rate.USD, 'EUR': rate.EUR, 'CNY': rate.CNY}
    add_rates(rates)
    return {'status': 'saved', 'date': formate_time}

@app.delete('/rates/{rate_id}')
def delete_rate_id(rate_id: int):
    delete_rate(rate_id)
    return {'status': 'delete', 'id': rate_id}

