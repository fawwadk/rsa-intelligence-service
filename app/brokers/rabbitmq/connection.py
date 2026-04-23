import pika
from app.config.settings import settings

connection = None
channel = None


def init_rabbitmq():
    global connection, channel

    connection = pika.BlockingConnection(
        pika.URLParameters(settings.RABBITMQ_URL)
    )

    channel = connection.channel()

    print("RabbitMQ Connected")


def get_channel():
    if channel is None:
        raise Exception("RabbitMQ not initialized")

    return channel, connection


def get_connection():
    if connection is None:
        raise Exception("RabbitMQ not initialized")

    return connection