import requests
url = input ('enter website url:')

try:
    response = requests.get(url, timeout=5)
    print('Online' if response.status_code == 200 else 'Offline')
except requests.exceptions.RequestException:
    print('Offline!')