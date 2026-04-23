import json
from app.brokers.rabbitmq.connection import get_channel
from app.handlers.ai_handler import handle_request


def start_consumer():

    channel, connection = get_channel()

    #  Declare queue (must match Node)
    channel.queue_declare(
        queue="ai_request_queue",
        durable=True
    )

    # Fair dispatch (important in production)
    channel.basic_qos(prefetch_count=1)

    # Bind consumer
    channel.basic_consume(
        queue="ai_request_queue",
        on_message_callback=handle_request
    )

    print("Intelligence Service Listening on ai_request_queue...")

    # Start listening (blocking call)
    channel.start_consuming()