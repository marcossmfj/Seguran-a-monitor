import os
from celery import Celery
from celery.schedules import crontab
from app.core.config import settings

celery_app = Celery(
    "worker",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
    include=["app.worker.tasks"]
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_routes={
        "app.worker.tasks.run_custom_pentest": {"queue": "scans"},
        "app.worker.tasks.run_full_scan": {"queue": "scans"},
        "app.worker.tasks.check_scheduled_scans": {"queue": "scans"},
        "app.worker.tasks.cleanup_old_logs": {"queue": "scans"}
    },
    beat_schedule={
        "check-scans-every-hour": {
            "task": "app.worker.tasks.check_scheduled_scans",
            "schedule": crontab(minute=0),
        },
        "cleanup-logs-daily": {
            "task": "app.worker.tasks.cleanup_old_logs",
            "schedule": crontab(hour=3, minute=0),
        },
    }
)
