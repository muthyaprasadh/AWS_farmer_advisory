import boto3

sns = boto3.client('sns')
TOPIC_ARN = "your-sns-arn"

def lambda_handler(event, context):
    message = event["message"]

    sns.publish(
        TopicArn=TOPIC_ARN,
        Message=message,
        Subject="Crop Alert"
    )

    return {"status": "sent"}