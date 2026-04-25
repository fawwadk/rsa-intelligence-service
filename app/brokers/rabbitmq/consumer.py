import json
from app.brokers.rabbitmq.connection import get_channel
from app.handlers.ai_handler import handle_request
from app.brokers.rabbitmq.queues import QUEUES

def start_consumer():

    channel, connection = get_channel()

    #  Declare queue (must match Node)
    channel.queue_declare(
        queue=QUEUES["AI_REQUEST"],
        durable=True
    )

    # Fair dispatch (important in production)
    channel.basic_qos(prefetch_count=1)

    # Bind consumer
    channel.basic_consume(
        queue=QUEUES["AI_REQUEST"],
        on_message_callback=handle_request
    )

    #print("CONSUMING QUEUE:", QUEUES["AI_REQUEST"])

    #print("Intelligence Service Listening on ai_request_queue...")

    # Start listening (blocking call)
    channel.start_consuming()