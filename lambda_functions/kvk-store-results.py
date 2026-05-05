import boto3
import uuid
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table("kvk-diagnoses")

def lambda_handler(event, context):
    item = {
        "diagnosis_id": str(uuid.uuid4()),
        "timestamp": datetime.utcnow().isoformat(),
        "farmer_id": event["farmer_id"],
        "disease": event["disease"]
    }

    table.put_item(Item=item)

    return {"status": "saved"}