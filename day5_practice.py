import requests

url = 'https://api.adviceslip.com/advice'
respons = requests.get(url)

if respons.status_code == 200:
    data = respons.json()
    print(f'Совет дня: {data['slip']['advice']}')
else:
    print("Ошибка запроса:", respons.status_code)
