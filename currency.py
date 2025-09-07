import requests
API_KEY = 'fca_live_3kF6lPcqro0FxuccvPDaCXc86CRV5T9n5l7MeR7x'
BASE_URL = f'https://api.freecurrencyapi.com/v1/latest?apikey={API_KEY}'


CURRENCIES = {'USD', 'CAD', 'EUR', 'AUD', 'CNY'}


def convert_currency(base):
    currencies = ','.join(CURRENCIES)
    url = f'{BASE_URL}&base_currency={base}&currencies={currencies}'

    try:
        response = requests.get(url)
        data = response.json()
        return data['data']
    except:
        print("Invalid base currency. Please try again.")
        return None


while True:
    base = input("Enter the base currency (q for quit):").upper()
    if base == 'Q':
        break

    data = convert_currency(base)
    if data is None:
        continue

    try:
        amount = float(input("Enter the amount: "))
        if amount <= 0:
            print("Amount must be positive. Please try again.")
            continue
    except:
        print("Invalid amount. Please try again.")
        continue

    del data[base]
    for ticker, value in data.items():
        print(f'{ticker}: {float(value)*amount}')
