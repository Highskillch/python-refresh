import requests
import json
from datetime import datetime

def get_currency_rates():
    try:
        url = "https://www.cbr-xml-daily.ru/daily_json.js"
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            val = response.json()
            usd = val['Valute']['USD']['Value']
            eur = val['Valute']['EUR']['Value']
            cny = val['Valute']['CNY']['Value']
            now = datetime.now()
            formatted_time = now.strftime("%Y/%m/%d, %H:%M:%S")
            rates = {'timestamp': formatted_time, 'USD': usd, 'EUR': eur, 'CNY': cny}
            return rates
        return None
    except requests.RequestException as error:
        print('Ошибка сети:', error)
        return None

def save_history(record, filename='currency_history.json'):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            history = json.load(file)
    except FileNotFoundError:
        history = []

    history.append(record)

    with open(filename, 'w', encoding='utf-8') as file:
        json.dump(history, file, ensure_ascii=False, indent=4)
    return len(history)

if __name__ == '__main__':
    currency_rates = get_currency_rates()
    if currency_rates is not None:
        total_history = save_history(currency_rates)
        print(f'Курс сохранён: ({currency_rates['timestamp']})!')
        print(f'USD:{currency_rates['USD']} | EUR:{currency_rates['EUR']} | CNY:{currency_rates['CNY']}')
        print(f'Всего записей в истории:{total_history}')

