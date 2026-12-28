// Needs a Jenkins agent with Python 3.12+ (with venv) and Docker installed.
pipeline {
    agent any

    environment {
        IMAGE = 'django-weather-app'
        DJANGO_DEBUG = 'true'
    }

    stages {
        stage('Install') {
            steps {
                sh '''
                    python3 -m venv venv
                    venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Check') {
            steps {
                sh 'venv/bin/python manage.py check'
            }
        }

        stage('Test') {
            steps {
                sh 'venv/bin/python manage.py test'
            }
        }

        stage('Build image') {
            steps {
                sh 'docker build -t "$IMAGE:$BUILD_NUMBER" .'
            }
        }
    }

    post {
        always {
            sh 'rm -rf venv'
        }
    }
}
