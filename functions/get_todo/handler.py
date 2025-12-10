import boto3
import json

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("todo-table")

def lambda_handler(event,context):

    items = []

    # first scan
    response = table.scan()
    items.extend(response.get("Items", []))


    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(items)
    }