import json
import boto3
import uuid

s3 = boto3.client('s3')
BUCKET = "kvk-crop-images"

def lambda_handler(event, context):
    file_name = f"{uuid.uuid4()}.jpg"

    url = s3.generate_presigned_url(
        'put_object',
        Params={'Bucket': BUCKET, 'Key': file_name},
        ExpiresIn=300
    )

    return {
        "statusCode": 200,
        "body": json.dumps({
            "upload_url": url,
            "image_key": file_name
        })
    }