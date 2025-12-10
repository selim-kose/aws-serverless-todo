import os
import boto3
import json

sns = boto3.client('sns')

#TOPIC_ARN = "arn:aws:sns:eu-north-1:095128161658:your-topic-name"
TOPIC_ARN = os.environ["TOPIC_ARN"]


def lambda_handler(event,context):
    print("Event recieved")
    detail = event["detail"]
    print(detail)

    message = f"New todo item added: {detail['todo']} !!!"

    response = sns.publish(
        TopicArn=TOPIC_ARN,
        Message=message,
        Subject='New Todo Event'
    )

    print("email sent")

    return "email sent"