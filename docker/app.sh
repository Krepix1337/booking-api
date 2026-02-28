#!/bin/sh
set -e

echo "Waiting for PostgreSQL..."
until pg_isready -h db -U postgres; do
  echo "PostgreSQL is unavailable - sleeping"
  sleep 2
done
echo "PostgreSQL is ready!"

echo "Creating database if not exists..."
PGPASSWORD=postgres psql -h db -U postgres -tc "SELECT 1 FROM pg_database WHERE datname = 'booking_app'" | grep -q 1 || \
PGPASSWORD=postgres psql -h db -U postgres -c "CREATE DATABASE booking_app"

echo "Running migrations..."
alembic upgrade head

echo "Starting app..."
exec gunicorn "app.main:app" --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000