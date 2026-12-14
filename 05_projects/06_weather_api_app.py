"""
CLI Weather Lookup App
-----------------------
Setup: pip install requests

Uses the free Open-Meteo API (https://open-meteo.com/) which needs NO API key
— great for learning how to call a real REST API. Wrapped in try/except so it
degrades gracefully with no internet access.
"""

import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODES = {
    0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Fog", 51: "Light drizzle", 61: "Slight rain", 63: "Moderate rain",
    65: "Heavy rain", 71: "Slight snow", 80: "Rain showers", 95: "Thunderstorm",
}


def geocode_city(city_name: str) -> dict | None:
    """Turn a city name into latitude/longitude using Open-Meteo's geocoding API."""
    try:
        resp = requests.get(GEOCODING_URL, params={"name": city_name, "count": 1}, timeout=5)
        resp.raise_for_status()
        results = resp.json().get("results")
        if not results:
            return None
        top = results[0]
        return {"name": top["name"], "country": top.get("country", ""), "lat": top["latitude"], "lon": top["longitude"]}
    except requests.exceptions.RequestException as e:
        print(f"Geocoding failed: {e}")
        return None


def get_current_weather(lat: float, lon: float) -> dict | None:
    try:
        resp = requests.get(
            WEATHER_URL,
            params={"latitude": lat, "longitude": lon, "current_weather": True},
            timeout=5,
        )
        resp.raise_for_status()
        return resp.json().get("current_weather")
    except requests.exceptions.RequestException as e:
        print(f"Weather fetch failed: {e}")
        return None


def describe_weather(weather_code: int) -> str:
    return WEATHER_CODES.get(weather_code, "Unknown conditions")


def lookup_weather(city_name: str):
    location = geocode_city(city_name)
    if not location:
        print(f"Could not find location data for '{city_name}' (no internet, or city not found).")
        return

    print(f"Location: {location['name']}, {location['country']} "
          f"(lat={location['lat']}, lon={location['lon']})")

    weather = get_current_weather(location["lat"], location["lon"])
    if not weather:
        print("Could not fetch current weather.")
        return

    print(f"Temperature: {weather['temperature']} C")
    print(f"Wind speed: {weather['windspeed']} km/h")
    print(f"Conditions: {describe_weather(weather['weathercode'])}")


if __name__ == "__main__":
    print("=== CLI Weather Lookup (Open-Meteo, no API key needed) ===\n")

    for city in ["Delhi", "Mumbai", "London"]:
        print(f"\n--- {city} ---")
        lookup_weather(city)

    print("\nTip: call lookup_weather('YourCity') to check any city.")
