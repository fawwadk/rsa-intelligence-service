import json

def handle_request(ch, method, properties, body):

     
    data = json.loads(body)

    print("Message received from Node:", data)

    issue = data.get("issue", "")

    # simple processing
    if "not starting" in issue.lower():
        result = "Battery issue likely"
    else:
        result = "General inspection required"

    print("AI Result:", result)

    # IMPORTANT: acknowledge message
    ch.basic_ack(delivery_tag=method.delivery_tag)