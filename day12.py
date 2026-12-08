import requests
from fastapi import FastAPI,  HTTPException
from datetime import datetime
import sqlite3
from pydantic import BaseModel

class type_rates(BaseModel):
    USD : float
    EUR : float
    CNY : float
    note: str = 'Запишите курс в ручную'

def init_db():
    with sqlite3.connect('day12.db') as conn:
        cursor = conn.cursor()
        cursor.execute("""CREATE TABLE IF NOT EXISTS day12 (id INTEGER PRIMARY KEY AUTOINCREMENT, timestamp TEXT, usd REAL, eur REAL, cny REAL)""")
    conn.close()

def add_rates(rate):
    conn = sqlite3.connect('day12.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO day12 (timestamp, usd, eur, cny) VALUES (?,?,?,?)",(rate['timestamp'], rate['USD'], rate['EUR'], rate['CNY']))
    conn.commit()
    conn.close()

def get_rates(limit: int = 10):
    conn = sqlite3.connect('day12.db')
    cursor = conn.cursor()
    cursor.execute("""SELECT id, timestamp, usd, eur, cny FROM day12 ORDER BY id DESC LIMIT ?""",(limit,))
    rows = cursor.fetchall()
    conn.commit()
    conn.close()
    return rows

def delete_rates(rate_id:int):
    conn = sqlite3.connect('day12.db')
    cursor = conn.cursor()
    cursor.execute("""DELETE FROM day12 WHERE id = ?""",(rate_id,))
    is_delete = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return is_delete

def update_rate(rate_id: int, usd: float, eur: float, cny: float):
    conn = sqlite3.connect('day12.db')
    cursor = conn.cursor()
    cursor.execute("""UPDATE day12 SET usd=?, eur=?, cny=? WHERE id =?""",(usd, eur, cny, rate_id))
    is_update = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return is_update


app = FastAPI()
init_db()

@app.get('/history')
def get_history(limit: int = 10):
    row = get_rates(limit)
    return {'count': len(row), 'history': row}

@app.post('/rates')
def create_rates(rate: type_rates):
    now = datetime.now()
    time_formate = now.strftime('%Y/%m/%d %H/%M/%S')
    rates = {'timestamp': time_formate, 'USD':rate.USD, 'EUR':rate.EUR, 'CNY': rate.CNY}
    add_rates(rates)
    return {'status': 'saved', 'date': time_formate}

@app.delete('/rates/{rate_id}')
def delete_rate_id(rate_id: int):
    deleted = delete_rates(rate_id)
    if not deleted:
        raise HTTPException(status_code=404, detail=f'Запись с ID {rate_id} не найдена')
    return {'status': 'deleted', 'id': rate_id}

@app.put('/rates/{rate_id}')
def update_rate_id(rate_id: int, rate: type_rates):
    updated = update_rate(rate_id, rate.USD, rate.EUR, rate.CNY)
    if not updated:
        raise HTTPException(status_code=404, detail=f'Запись с ID {rate_id} не найдена')
    return {'status': 'updated', 'id': rate_id}
    