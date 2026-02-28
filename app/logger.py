import logging
import sys
from datetime import datetime, timezone
from typing import Optional

from pythonjsonlogger import jsonlogger

from app.config import settings


class CustomJsonFormatter(jsonlogger.JsonFormatter):

    def add_fields(self, log_record: dict, record: logging.LogRecord, message_dict: dict) -> None:
        super().add_fields(log_record, record, message_dict)
        if not log_record.get("timestamp"):
            now = datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")
            log_record["timestamp"] = now
        if log_record.get("level"):
            log_record["level"] = log_record["level"].upper()
        else:
            log_record["level"] = record.levelname
        if not log_record.get("logger"):
            log_record["logger"] = record.name
        if not log_record.get("process"):
            log_record["process"] = record.process
        if not log_record.get("thread"):
            log_record["thread"] = record.thread
        if not log_record.get("threadName"):
            log_record["threadName"] = record.threadName
        if record.exc_info and not log_record.get("exception"):
            log_record["exception"] = self.formatException(record.exc_info)


def setup_logger(
        name: Optional[str] = None,
        log_level: Optional[str] = None,
        json_format: bool = True
) -> logging.Logger:
    logger = logging.getLogger(name) if name else logging.getLogger()
    logger.handlers.clear()
    level = log_level or getattr(settings, "LOG_LEVEL", "INFO")
    logger.setLevel(getattr(logging, level.upper(), logging.INFO))
    handler = logging.StreamHandler(sys.stdout)
    if json_format:
        formatter = CustomJsonFormatter(
            "%(timestamp)s %(level)s %(name)s %(message)s %(module)s %(funcName)s %(lineno)s"
        )
    else:
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(module)s:%(funcName)s:%(lineno)d - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )

    handler.setFormatter(formatter)
    logger.addHandler(handler)
    if not name:
        logger.propagate = False

    return logger

logger = setup_logger(
    name=__name__,
    log_level=getattr(settings, "LOG_LEVEL", "INFO"),
    json_format=getattr(settings, "LOG_JSON_FORMAT", True)
)

def get_logger(name: Optional[str] = None) -> logging.Logger:
    if name:
        return logging.getLogger(name)
    return logger