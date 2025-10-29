# Use a small official Python image
FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1
WORKDIR /app

# Install build dependencies then cleanup apt caches to keep image small
RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install Python deps
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project
COPY . .

# Collect static files (ensure STATIC_ROOT is set in settings.py if you use this)
RUN python manage.py collectstatic --noinput || true

# Use gunicorn to serve the app on port 8080 (Cloud Run expects 8080)
CMD ["gunicorn", "djangoproject.wsgi:application", "--bind", "0.0.0.0:8080", "--workers", "3"]
