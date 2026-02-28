from celery import Celery

from app.config import settings

celery = Celery("tasks")

celery.conf.broker_url = f"redis://{settings.REDIS_HOST}:{settings.REDIS_PORT}"
celery.conf.result_backend = f"redis://{settings.REDIS_HOST}:{settings.REDIS_PORT}"
celery.conf.worker_pool = "solo"

celery.autodiscover_tasks(["app.tasks.tasks"])