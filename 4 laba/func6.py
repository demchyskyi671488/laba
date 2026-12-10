import requests
def f6():
    return f"Статус Google: {requests.get('https://google.com').status_code}"