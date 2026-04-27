import json
from app.brokers.rabbitmq.connection import get_channel
from app.handlers.ai_handler import handle_request
from app.brokers.rabbitmq.queues import QUEUES


def callback(ch, method, properties, body):

    try:
        # parse message
        data = json.loads(body)

        # business logic
        handle_request(data)

        # success ack
        ch.basic_ack(delivery_tag=method.delivery_tag)

    except Exception as e:

        print("Error processing message:", e)

        # reject message (no requeue for now)
        ch.basic_nack(
            delivery_tag=method.delivery_tag,
            requeue=False
        )


def start_consumer():

    channel, connection = get_channel()

    # declare queue
    channel.queue_declare(
        queue=QUEUES["AI_REQUEST"],
        durable=True
    )

    # fair dispatch (1 message at a time per worker)
    channel.basic_qos(prefetch_count=1)

    # bind callback (UPDATED)
    channel.basic_consume(
        queue=QUEUES["AI_REQUEST"],
        on_message_callback=callback
    )

    print("Listening on:", QUEUES["AI_REQUEST"])

    channel.start_consuming()