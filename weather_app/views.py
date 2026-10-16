from django.shortcuts import render
import datetime
import requests


API_KEY = "2389b2109725e9dc075294dc44b7dc46"


def home(request):
    city = "noida"
    error = None
    description = None
    icon = None
    temp = None
    day = None

    if request.method == "POST":
        city = request.POST.get("city", "").strip()

    if not city:
        error = "Please enter a city name."

    else:
        url = "https://api.openweathermap.org/data/2.5/weather"

        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric",
        }

        try:
            response = requests.get(
                url,
                params=params,
                timeout=10
            )

            data = response.json()

            print("CITY ENTERED:", city)
            print("API STATUS:", response.status_code)
            print("API RESPONSE:", data)

            if response.status_code == 200:
                description = data["weather"][0]["description"]
                icon = data["weather"][0]["icon"]
                temp = data["main"]["temp"]
                day = datetime.date.today()

                error = None

            elif response.status_code == 404:
                error = (
                    f"City '{city}' not found. "
                    "Chashma 🤓 pehn aur spelling thik kr iski!!"
                )

            elif response.status_code == 401:
                error = "API key invalid hai ya activate nahi hui."

            else:
                error = (
                    "Weather API error: "
                    + str(data.get("message", "Please try again."))
                )

        except requests.RequestException as exc:
            print("REQUEST ERROR:", exc)
            error = "Internet connection check karo aur dobara try karo."

        except (KeyError, IndexError, TypeError, ValueError) as exc:
            print("DATA ERROR:", exc)
            error = "Weather data mein kuch gadbad hai."

    return render(request, "index.html", {
        "description": description,
        "icon": icon,
        "temp": temp,
        "day": day,
        "city": city,
        "error": error,
    })