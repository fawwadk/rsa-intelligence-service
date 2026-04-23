import pika
from app.config.settings import settings


def get_connection():
    return pika.BlockingConnection(
        pika.URLParameters(settings.RABBITMQ_URL)
    )


def get_channel():
    connection = get_connection()
    channel = connection.channel()

    return channel, connection