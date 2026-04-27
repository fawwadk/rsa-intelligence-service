import json

from clients.auth_client import get_mechanics

def callback(ch, method, properties, body):

    data = json.loads(body)

    mechanics = get_mechanics()

    print(mechanics)