import requests

# Ask user for city name
city = input("Enter city name: ")

# API key from OpenWeatherMap
api_key = "4341d4644fc166dde04cc29c665df1d8"

# Create API URL
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

# Send request to API
response = requests.get(url)

# Convert response to dictionary
data = response.json()

# Check if city is valid
print(data)
if data["cod"] != 200:
    print("City not found. Please enter a valid city.")
else:
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    condition = data["weather"][0]["description"]

    print("\nWeather Details")
    print("----------------")
    print("City:", city)
    print("Temperature:", temperature, "°C")
    print("Humidity:", humidity, "%")
    print("Condition:", condition)