from celery import shared_task
import logging

logger = logging.getLogger(__name__)


@shared_task
def add_numbers(x, y):
    result = x + y
    logger.info(f"add_numbers task: {x} + {y} = {result}")
    return result


@shared_task
def say_hello(name):
    message = f"Hello, {name}! This task ran successfully 🎉"
    logger.info(message)
    return message