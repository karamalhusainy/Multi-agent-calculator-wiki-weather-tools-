from langchain_core.tools import tool
import requests

@tool
def open_meteo_weather(location: str) -> str:
    """
    Get current weather for a location using Open-Meteo (free).
    Input format: 'CityName,latitude,longitude'
    Example: 'Amman,31.95,35.93'
    """

    try:
        # Parse location
        city, lat, lon = map(str.strip, location.split(","))

        # Build Open-Meteo URL
        url = (
            f"https://api.open-meteo.com/v1/forecast"
            f"?latitude={lat}&longitude={lon}&current_weather=true"
        )

        response = requests.get(url, timeout=10)
        data = response.json()

        # Extract weather
        current = data.get("current_weather", {})

        temp = current.get("temperature")
        code = current.get("weathercode")

        # Simple mapping of weather codes
        code_map = {
            0: "Clear sky",
            1: "Mainly clear",
            2: "Partly cloudy",
            3: "Overcast",
            45: "Fog",
            48: "Depositing rime fog",
            51: "Light drizzle",
            53: "Moderate drizzle",
            55: "Dense drizzle",
            61: "Slight rain",
            63: "Moderate rain",
            65: "Heavy rain",
            80: "Rain showers",
            95: "Thunderstorm",
        }

        weather_desc = code_map.get(code, f"Weather code {code}")

        return (
            f"Current weather in {city}:\n"
            f"Temperature: {temp}°C\n"
            f"Conditions: {weather_desc}"
        )

    except Exception as e:
        return f"Weather API error: {str(e)}"