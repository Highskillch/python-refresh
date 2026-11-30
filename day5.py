import requests

url = "https://cbr-xml-daily.ru/daily_json.js"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    valutes = data['Valute']
    for code, info in valutes.items():
        print(f'{code} ({info['Name']}): {info['Value']} руб.')
else:
    print("Ошибка запроса:", response.status_code)

