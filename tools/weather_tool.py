from crewai.tools import tool
import requests
import os

@tool("Weather Tool")
def get_weather(city: str) -> str:
    """
    This tool calls REAL Weather API (OpenWeatherMap)
    Used by weather agent to decide indoor/outdoor dining
    """

    api_key = os.getenv("OPENWEATHER_API_KEY")

    # If API key is missing → return safe response
    if not api_key:
        return "Weather unavailable (missing API key)"

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    response = requests.get(url, params=params)
    data = response.json()

    # Handle API failure
    if response.status_code != 200:
        return f"Weather error: {data.get('message')}"

    weather = data["weather"][0]["description"]
    temp = data["main"]["temp"]

    return f"{city}: {weather}, {temp}°C"