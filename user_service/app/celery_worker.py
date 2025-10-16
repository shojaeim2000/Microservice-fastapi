from celery import Celery

celery_app = Celery(
    "tasks",
    broker="amqp://guest:guest@localhost:5672//"
)

@celery_app.task
def example_task(x, y):
    return x + y