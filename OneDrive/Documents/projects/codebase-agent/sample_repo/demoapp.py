import requests

API_KEY = "12345"

def fetch_weather(city):

    url = f"https://weatherapi.com/{city}"

    response = requests.get(url)

    return response.json()