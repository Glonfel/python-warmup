def classify_temperature(temp):
    if temp <= 0:
        return "Freezing!"
    elif temp > 30:
        return "Too Hot!"
    else:
        return "Comfortable!"

city_temps = [
    {"city": "London", "temp": 12},
    {"city": "Cairo", "temp": 34},
    {"city": "São Paulo", "temp": -5},
    {"city": "Texas", "temp": 6767420},
    {"city": "Lutie", "temp": -44}
]

for reading in city_temps:
    print(reading["city"], "temperature is ", classify_temperature(reading["temp"]))