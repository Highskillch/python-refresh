import requests

url = "https://catfact.ninja/fact"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print(f'Случайный факт о котах: {data['fact']}.')
else:
    print('Ошибка запроса:', response.status_code)
