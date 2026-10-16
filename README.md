🌦️ Django Weather App | CI/CD with Jenkins

A Python Django web application project maintained with a Jenkins CI/CD pipeline. This repository provides a foundation for running a Django application and automating build and deployment workflows.

📌 Project Overview

The Django Weather App repository contains a Django-based web application along with the files required to manage dependencies and run the project locally.

It can also be used to practise DevOps workflows, including automated builds, dependency installation, application validation, and continuous integration using Jenkins.

✨ Key Highlights
🐍 Python & Django — Backend web application framework.
📦 Dependency Management — Python packages managed through requirements.txt.
🔄 Jenkins CI/CD — Repository intended for Jenkins pipeline integration.
🗄️ SQLite Database — Local database file included in the repository.
🛠️ Easy Setup — Run the Django development server locally.
🚀 DevOps Practice — A starting point for automating application workflows.
Note: Features such as live weather API integration, automated tests, and deployment depend on the actual application and Jenkins pipeline configuration.
🧰 Tech Stack
Technology	Purpose
Python	Programming language
Django	Backend web framework
SQLite	Local database
pip	Python dependency management
Git & GitHub	Version control and source code hosting
Jenkins	CI/CD pipeline automation
📂 Project Structure
tep-repo-Django-weather-app/
│
├── artifact/
├── mausam_ke_haal/
├── weather_app/
├── manage.py
├── requirements.txt
├── README.md
└── db.sqlite3


The directory structure above reflects the repository's visible files and folders. Application-specific modules and pipeline files may vary.

⚙️ Prerequisites

Make sure you have the following installed:

Python 3.x
pip
Git
Jenkins (optional, if you want to configure the CI/CD workflow)
🚀 Getting Started
1. Clone the Repository
git clone https://github.com/pranjulvishwari123/tep-repo-Django-weather-app.git

2. Navigate to the Project Directory
cd tep-repo-Django-weather-app

3. Create a Virtual Environment
python -m venv venv


Activate the environment.

Windows:

venv\Scripts\activate


Linux / macOS:

source venv/bin/activate

4. Install Dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt

5. Apply Database Migrations
python manage.py migrate

6. Start the Development Server
python manage.py runserver


Open the following URL in your browser:

http://127.0.0.1:8000/

If the project requires environment variables or additional setup, configure those before starting the server.

🔄 Jenkins CI/CD Integration

Jenkins can be used to automate the application's build and validation workflow.

Suggested Pipeline Workflow
Source Code Management — Fetch the latest code from GitHub.
Environment Setup — Prepare the required Python environment.
Dependency Installation — Install packages from requirements.txt.
Application Validation — Run Django system checks.
Automated Testing — Execute the project's tests, if configured.
Deployment — Deploy the application when the required pipeline stages and deployment configuration are available.
Example Jenkins Commands

The following commands can be used as a starting point for a Jenkins pipeline:

python -m pip install -r requirements.txt
python manage.py check
python manage.py test


These commands should be run in an environment with Python and the project's dependencies installed. The test stage should be adjusted if the project has additional setup requirements.

Important: These are suggested pipeline steps, not a claim that all stages are already configured in this repository.

🔐 Security Best Practices
Never commit API keys, passwords, or production secrets.
Store sensitive configuration in Jenkins Credentials or environment variables.
Keep SECRET_KEY and other production settings outside source control.
Use DEBUG=False in production.
Avoid committing local virtual environments or unnecessary generated files.
Do not use a local SQLite database file as a production database without evaluating the application's requirements.
🛠️ Troubleshooting

Dependency installation fails

python -m pip install -r requirements.txt


Check your Python version and the error reported by pip.

Database or migration errors

python manage.py makemigrations
python manage.py migrate


Django configuration errors

python manage.py check


Port 8000 is already in use

python manage.py runserver 8001


Then open http://127.0.0.1:8001/.

🎯 Future Improvements
Configure a complete Jenkins pipeline.
Add automated tests and code quality checks.
Integrate GitHub webhook triggers.
Add environment-based configuration.
Configure automated deployment to a suitable hosting platform.
Add application screenshots and a live demo link, if available.
👨‍💻 Author

Pranjul Vishwari

GitHub: @pranjulvishwari123
Repository: Django Weather App
📄 License

No license has been specified in this README. Add a license section after selecting and including an appropriate license file in the repository.

⭐ If you find this project useful, consider giving the repository a star!
