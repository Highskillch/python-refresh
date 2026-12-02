import json
import requests

url = 'https://www.cbr-xml-daily.ru/daily_json.js'
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    usd = data['Valute']['USD']['Value']
    eur = data['Valute']['EUR']['Value']
    cny = data['Valute']['CNY']['Value']
else:
    print('Ошибка запроса:', response.status_code)

rates = {'EUR': eur, 'USD': usd, 'CNY': cny}

with open('rates.json','w', encoding='utf-8') as file:
    json.dump(rates, file, ensure_ascii=False, indent = 4)

with open('rates.json', 'r', encoding='utf-8') as file:
    loaded_rates = json.load(file)
    print('Курс юаня:', loaded_rates['CNY'])
