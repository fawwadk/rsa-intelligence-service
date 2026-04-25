import json

import pika

from app.services.dispatch_service import process_request

def handle_request(ch, method, properties, body):
  
    data = json.loads(body.decode("utf-8"))
    
    mechanics = data.get("mechanics", []) 
    #  CALL DISPATCH HERE
    result = process_request(data, mechanics)
    response = {
        "requestId": data.get("requestId"),
        "result": result
    }

    #print("FINAL RESPONSE:", response)

    
    #  SEND BACK TO NODE (IMPORTANT PART)
    ch.basic_publish(
        exchange="",
        routing_key=properties.reply_to,   # comes from Node
        body=json.dumps(response),
        properties=pika.BasicProperties(
            correlation_id=properties.correlation_id
        )
    )

    ch.basic_ack(delivery_tag=method.delivery_tag)