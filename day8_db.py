import requests
import sqlite3
from datetime import datetime

def get_currency_rates():
    try:
        url = 'https://www.cbr-xml-daily.ru/daily_json.js'
        respons = requests.get(url, timeout=5)
        if respons.status_code == 200:
            val = respons.json()
            usd = val['Valute']['USD']['Value']
            eur = val['Valute']['EUR']['Value']
            cny = val['Valute']['CNY']['Value']
            now = datetime.now()
            formatted_time = now.strftime("%Y/%m/%d, %H:%M:%S")
            rates = {'timestamp': formatted_time, 'USD': usd, 'EUR': eur, 'CNY': cny}
            return rates
        return None
    except requests.RequestException as error:
        print("Ошибка сети:", error)
        return None
    
def init_db():
    with sqlite3.connect('currencies.db') as conn:
        cursor = conn.cursor()
        cursor.execute("""CREATE TABLE IF NOT EXISTS rates_history (id INTEGER PRIMARY KEY AUTOINCREMENT, timestamp TEXT, usd REAL, eur REAL, cny REAL)""")
    conn.close()


def save_rates(rates):
    with sqlite3.connect('currencies.db') as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO rates_history (timestamp, usd, eur, cny) VALUES (?,?,?,?)",(rates['timestamp'],rates['USD'],rates['EUR'],rates['CNY']))
    conn.close()

def get_all_rates():
    conn = sqlite3.connect('currencies.db')
    cursor = conn.cursor()
    cursor.execute("""SELECT id, timestamp, usd, eur, cny FROM rates_history""")
    rows = cursor.fetchall()
    conn.commit()
    conn.close()
    return rows


if __name__ == "__main__":
    init_db()
    currency_rates = get_currency_rates()
    if currency_rates is not None:
        save_rates(currency_rates)
        rows = get_all_rates()
        for row in rows:
            print(f'ID: {row[0]}, Timestamp: {row[1]}, USD: {row[2]}, EUR: {row[3]}, CNY: {row[4]}.')