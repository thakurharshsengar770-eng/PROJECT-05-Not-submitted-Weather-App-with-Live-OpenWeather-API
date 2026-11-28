
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5"


# Get current weather
def get_weather(city):
    url = f"{BASE_URL}/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        print("\n========== CURRENT WEATHER ==========")
        print("City:", data["name"])
        print("Temperature:", data["main"]["temp"], "°C")
        print("Feels Like:", data["main"]["feels_like"], "°C")
        print("Humidity:", data["main"]["humidity"], "%")
        print("Weather:", data["weather"][0]["description"])
        print("Wind Speed:", data["wind"]["speed"], "m/s")

    except requests.exceptions.HTTPError:
        if response.status_code == 404:
            print("City not found. Please enter a valid city.")
        elif response.status_code == 401:
            print("Invalid API key or API key not activated.")
        else:
            print("Weather API error:", response.status_code)

    except requests.exceptions.RequestException as error:
        print("Connection error:", error)


# Get 5-day forecast
def get_forecast(city):
    url = f"{BASE_URL}/forecast"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        print("\n========== 5-DAY FORECAST ==========")

        for item in data["list"]:
            print("\nDate and Time:", item["dt_txt"])
            print("Temperature:", item["main"]["temp"], "°C")
            print("Weather:", item["weather"][0]["description"])
            print("Humidity:", item["main"]["humidity"], "%")

    except requests.exceptions.RequestException as error:
        print("Forecast error:", error)


# Main application
def main():
    if not API_KEY:
        print("API key missing. Please configure your .env file.")
        return

    while True:
        print("\n========== WEATHER APPLICATION ==========")
        print("1. Check Current Weather")
        print("2. Check 5-Day Forecast")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            city = input("Enter city name: ").strip()
            if city:
                get_weather(city)
            else:
                print("Please enter a city name.")

        elif choice == "2":
            city = input("Enter city name: ").strip()
            if city:
                get_forecast(city)
            else:
                print("Please enter a city name.")

        elif choice == "3":
            print("Thank you for using Weather App!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
