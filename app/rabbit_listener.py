import pika
import json
from services.eta_service import calculate_eta

connection = pika.BlockingConnection(
    pika.ConnectionParameters("localhost")
)

channel = connection.channel()
channel.queue_declare(queue="intelligence_requests", durable=True)
channel.queue_declare(queue="intelligence_responses", durable=True)

def process_message(ch, method, properties, body):
    data = json.loads(body)

    request_id = data["requestId"]
    payload = data["payload"]

    # intelligence processing
    eta = calculate_eta(payload)
    ranked = rank_drivers(payload)

    response = {
        "requestId": request_id,
        "eta": eta,
        "rankedDrivers": ranked["ranked_drivers"]
    }

    # send back result
    channel.basic_publish(
        exchange="",
        routing_key="intelligence_responses",
        body=json.dumps(response),
    )

    print("Processed intelligence request")


channel.basic_consume(
    queue="intelligence_requests",
    on_message_callback=process_message,
    auto_ack=True
)

print("Intelligence Worker Started...")
channel.start_consuming()