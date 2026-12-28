import logging

import requests
from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import render
from django.utils import timezone

logger = logging.getLogger(__name__)

WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
DEFAULT_CITY = "Noida"


def get_weather(city):
    """Return (weather, error) for a city. Exactly one of them is None."""
    if not settings.OPENWEATHER_API_KEY:
        return None, "The weather service is not configured. Set OPENWEATHER_API_KEY."

    try:
        response = requests.get(
            WEATHER_URL,
            params={"q": city, "appid": settings.OPENWEATHER_API_KEY, "units": "metric"},
            timeout=10,
        )
    except requests.RequestException as exc:
        # Log only the type: the full message can contain the API key.
        logger.error("Weather API request failed: %s", type(exc).__name__)
        return None, "Could not reach the weather service. Please try again."

    if response.status_code == 404:
        return None, f"City '{city}' was not found. Please check the spelling."

    if response.status_code != 200:
        logger.error("Weather API returned status %s", response.status_code)
        return None, "The weather service is not available right now."

    try:
        data = response.json()
        return {
            "city": data["name"],
            "temp": data["main"]["temp"],
            "description": data["weather"][0]["description"],
            "icon": data["weather"][0]["icon"],
        }, None
    except (KeyError, IndexError, TypeError, ValueError):
        logger.exception("Weather API returned unexpected data")
        return None, "The weather service sent an unexpected response."


def home(request):
    city = DEFAULT_CITY
    if request.method == "POST":
        city = request.POST.get("city", "").strip()

    if city:
        weather, error = get_weather(city)
    else:
        weather, error = None, "Please enter a city name."

    context = {
        "city": city,
        "error": error,
        "city_not_found": bool(error and "was not found" in error),
        "day": timezone.localdate(),
    }
    context.update(weather or {})
    return render(request, "index.html", context)


def health(request):
    """Used by Docker to check that the app is running."""
    return HttpResponse("ok", content_type="text/plain")
