import requests

city = input("Enter city name: ")

cities = {
    "vijayawada": (16.5062, 80.6480),
    "hyderabad": (17.3850, 78.4867),
    "delhi": (28.6139, 77.2090)
}

city = city.lower()

if city in cities:
    lat, lon = cities[city]

    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"

    response = requests.get(url)
    data = response.json()

    print("\nWeather Report")
    print("Temperature:", data["current_weather"]["temperature"], "°C")
    print("Wind Speed:", data["current_weather"]["windspeed"], "km/h")
else:
    print("City not found")







Enter city name: vijayawada

Weather Report
Temperature: 31 °C
Wind Speed: 10 km/h
