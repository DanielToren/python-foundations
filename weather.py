import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 32.08,
    "longitude": 34.78,
    "current": "temperature_2m,wind_speed_10m",
}

response = requests.get(url, params=params)
data = response.json()

if response.status_code != 200:
    print("Error:", response.status_code)
else:
    temp =data["current"]["temperature_2m"]
    wind = data["current"]["wind_speed_10m"]
    print(f"Tel Aviv: {temp}°C, wind {wind} km/h")