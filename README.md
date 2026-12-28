<div align="center">

# 🌦️ Weather App
### Search a city → See its weather. Tested first, then packed with Docker. 🐳

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Framework-Django-092E20?logo=django&logoColor=white)
![Docker](https://img.shields.io/badge/Container-Docker-2496ED?logo=docker&logoColor=white)
![Jenkins](https://img.shields.io/badge/CI-Jenkins-D24939?logo=jenkins&logoColor=white)
![OpenWeather](https://img.shields.io/badge/API-OpenWeather-EB6E4B)

**A small Django app with tests, a Docker image and a Jenkins pipeline.**

[Demo](#-demo) • [Architecture](#-architecture) • [Pipeline](#-the-jenkins-pipeline) • [Security](#-security) • [Quick Start](#-quick-start) • [Structure](#-project-structure)

</div>

---

## 🎯 What's This?

Type a city and get its current temperature and conditions. The app is small on purpose, so the focus stays on the DevOps side: testing it, building it and running it the same way everywhere.

| Layer | Tech |
|---|---|
| 🎨 Frontend | HTML, CSS, Django templates |
| ⚙️ Backend | Python + Django |
| 🌐 Weather data | OpenWeather API |
| 🚀 App server | Gunicorn |
| 📦 Container | Docker |
| 🤖 CI | Jenkins |

---

## 📸 Demo

| Weather for a city | City not found | On a phone |
|---|---|---|
| ![Weather for Noida](docs/01-weather.png) | ![Message for a misspelled city](docs/02-city-not-found.png) | ![Phone view](docs/03-mobile.png) |

*Screenshots were taken with sample data.*

---

## 🧩 Architecture

```mermaid
flowchart LR
    U([👤 User]) -->|city name| APP
    subgraph DOCKER["🐳 Docker container"]
        APP[Gunicorn + Django]
    end
    APP -->|request| OW[(🌐 OpenWeather API)]
    OW -->|weather data| APP
    ENV{{🔑 Environment variables}} -.keys.-> APP
```

---

## 🔄 The Jenkins Pipeline

```mermaid
flowchart LR
    A[📥 Install] --> B[🔍 Check] --> C[🧪 Test] --> D[🐳 Build image]
```

If one stage fails, the rest do not run.

<details>
<summary><b>👉 What each stage does</b></summary>

1. **Install** the Python packages in a clean virtual environment
2. **Check** the Django configuration
3. **Test** the app
4. **Build image** with Docker, tagged with the Jenkins build number

The Jenkins agent needs Python 3.12 or newer and Docker.

</details>

<details>
<summary><b>🧪 What the tests cover</b></summary>

- Weather is shown for a valid city
- The first visit shows the default city
- A misspelled city gives a clear message
- An empty search does not call the API
- Network failures and unexpected API responses do not crash the app
- A missing API key is explained
- The health check responds

The tests use fake API responses, so they need no key and no internet.

</details>

---

## 🔐 Security

- 🔑 **No keys in the code**: they are read from environment variables
- 🚫 **`.env` is ignored** by Git and Docker
- 🙈 **Safe logs**: a failed request never writes the API key to the logs
- 👤 **Non-root container**: the app runs as a normal user
- ❤️ **Health check**: Docker checks `/health/` every 30 seconds

---

## ⚡ Quick Start

<details open>
<summary><b>🧰 Prerequisites</b></summary>

- [ ] Docker
- [ ] A free API key from [OpenWeather](https://openweathermap.org/api)

</details>

<details>
<summary><b>1️⃣ Clone</b></summary>

```bash
git clone https://github.com/lakshayagreat/Django-weather-app.git
cd Django-weather-app
```

</details>

<details>
<summary><b>2️⃣ Add your settings</b></summary>

```bash
cp .env.example .env
```

Then open `.env` and fill in your values:

| Variable | What it is for |
|---|---|
| `OPENWEATHER_API_KEY` | Key for the weather API |
| `DJANGO_SECRET_KEY` | Django's secret key, required when debug is off |
| `DJANGO_ALLOWED_HOSTS` | Host names the app answers to, separated by commas |
| `DJANGO_DEBUG` | `true` for local development only |

</details>

<details>
<summary><b>3️⃣ Run it</b></summary>

```bash
docker build -t django-weather-app .
docker run --rm -p 8000:8000 --env-file .env django-weather-app
```

Open http://localhost:8000 🎉

</details>

<details>
<summary><b>🧪 Run the tests</b></summary>

```bash
python -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate
pip install -r requirements.txt
export DJANGO_DEBUG=true    # Windows PowerShell: $env:DJANGO_DEBUG="true"
python manage.py test
```

</details>

---

## 📁 Project Structure

```text
Django-weather-app/
├── mausam_ke_haal/      # Django settings and URLs
├── weather_app/         # views, templates, styles and tests
├── docs/                # screenshots
├── Dockerfile
├── Jenkinsfile          # CI pipeline
├── .env.example         # settings to copy into .env
└── requirements.txt
```

---

## 🧠 What I Have Learnt

`Django` · `Automated testing` · `Docker` · `Jenkins pipelines` · `Environment variables` · `API error handling` · `Health checks`

---

<div align="center">

**Built by [Lakshaya Sharma](https://www.linkedin.com/in/lakshayasharma-devops/)**, started as a shared practice project with a friend

</div>
