#!/bin/sh

if [ "$1" = "celery" ]; then
    echo "Starting Celery worker..."
    exec celery -A app.tasks.celery:celery worker --loglevel=INFO
elif [ "$1" = "flower" ]; then
    echo "Starting Flower..."
    exec celery -A app.tasks.celery:celery flower --port=5555
fi