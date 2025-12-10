import boto3
import json
import uuid

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('todo-table')
eb = boto3.client("events")


def lambda_handler(event,context):

    todo = json.loads(event['body'])

    print(event)
    print(context)

    if 'sk' not in todo or 'todo' not in todo:
        return {
            'statusCode': 400,
            'body': json.dumps({'error': 'Missing required fields'})
        }

    # 1. Put Item to DynamoDB 
    table.put_item(Item={
        "pk": str(uuid.uuid4()),
        "sk": todo["sk"],
        "todo": todo['todo']
    })

    
    # 2. Publish event to EventBridge
    eb.put_events(
        Entries=[
            {
                "Source": "todo.api",
                "DetailType": "TodoCreated",
                "Detail": json.dumps(todo),
                "EventBusName": "todo-bus"
            }
        ]
    )
    print("event sent")

    return {
        'statusCode': 200,
        'body': json.dumps(todo)
    }

