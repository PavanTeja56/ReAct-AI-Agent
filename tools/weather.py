
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")


def get_weather(city: str) -> str:
    """Fetch current weather information for a city."""

    if not API_KEY:
        return "Error: OpenWeatherMap API key is missing."

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"]

        result = (
            f"Weather in {city}:\n"
            f"Temperature: {temperature}°C\n"
            f"Feels like: {feels_like}°C\n"
            f"Humidity: {humidity}%\n"
            f"Conditions: {description}"
        )

        return result

    except requests.exceptions.HTTPError:
        return f"Error: Unable to retrieve weather for {city}."

    except requests.exceptions.RequestException as e:
        return f"Network error: {str(e)}"

    except (KeyError, IndexError, ValueError):
        return "Error: Unexpected weather API response."


if __name__ == "__main__":
    print(get_weather("Rajahmundry"))
