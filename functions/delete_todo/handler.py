import boto3
import json

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('todo-table')

def lambda_handler(event,context):

    table.delete_item(Key={
        'pk': event['pathParameters']['pk'],
        'sk': 'todo_item'  
    })

    return {
        'statusCode': 200,
        'body': json.dumps({'message': 'Todo deleted successfully'})
    }
