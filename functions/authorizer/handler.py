import json

def lambda_handler(event, context):
    print("Event:", event)

    response = { 
        "isAuthorized": False,
    }

    headers = event.get("headers", {})
    api_key = headers.get("x-api-key")

    valid_api_keys = ["topsecret", "password", "1234567"]

    if api_key in valid_api_keys:
        response["isAuthorized"] = True

    return response
