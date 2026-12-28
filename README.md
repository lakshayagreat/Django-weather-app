# Weather App

A small Django app that shows the current weather for any city, with tests, a Docker image and a Jenkins pipeline.

![Weather for Noida and the message for a misspelled city](docs/screenshot.png)

*Screenshot taken with sample data.*

## Tech stack

Python, Django, OpenWeather API, Docker, Jenkins

## Pipeline

The [`Jenkinsfile`](Jenkinsfile) runs these stages in order. If one fails, the rest do not run.

1. **Install** the Python packages
2. **Check** the Django configuration
3. **Test** the app
4. **Build image** with Docker, tagged with the build number

The Jenkins agent needs Python 3.12 or newer and Docker.

## Run it with Docker

You need a free API key from [OpenWeather](https://openweathermap.org/api).

```bash
git clone https://github.com/lakshayagreat/Django-weather-app.git
cd Django-weather-app
cp .env.example .env        # then add your own values to .env
docker build -t django-weather-app .
docker run --rm -p 8000:8000 --env-file .env django-weather-app
```

Open http://localhost:8000

## Run the tests

The tests use fake API responses, so they need no API key.

```bash
python -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate
pip install -r requirements.txt
export DJANGO_DEBUG=true    # Windows PowerShell: $env:DJANGO_DEBUG="true"
python manage.py test
```

## Settings

| Variable | What it is for |
|---|---|
| `OPENWEATHER_API_KEY` | Key for the weather API |
| `DJANGO_SECRET_KEY` | Django's secret key, required when debug is off |
| `DJANGO_ALLOWED_HOSTS` | Host names the app answers to, separated by commas |
| `DJANGO_DEBUG` | `true` for local development only |

Keys are read from environment variables and are not stored in the code.

## Credits

Started as a shared practice project with a friend.
