FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
# DEBUG is on only for this build step, so no real secret key is needed here.
RUN DJANGO_DEBUG=true python manage.py collectstatic --noinput

RUN useradd --create-home app
USER app

EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health/')"
CMD ["gunicorn", "mausam_ke_haal.wsgi:application", "--bind", "0.0.0.0:8000"]
