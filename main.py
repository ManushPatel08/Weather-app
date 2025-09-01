from weather_api import get_weather

city = input("Enter city name: ")
weather = get_weather(city)

if "error" in weather:
    print("Error:", weather["error"])
else:
    print(f"Weather in {weather['city']}:")
    print(f"Temperature: {weather['temp']}°C")
    print(f"Humidity: {weather['humidity']}%")
    print(f"Description: {weather['desc']}")