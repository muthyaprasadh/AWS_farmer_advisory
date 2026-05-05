import boto3

rekognition = boto3.client('rekognition')
BUCKET = "kvk-crop-images"
MODEL_ARN = "your-model-arn"

def lambda_handler(event, context):
    image_key = event["image_key"]

    response = rekognition.detect_custom_labels(
        ProjectVersionArn=MODEL_ARN,
        Image={'S3Object': {'Bucket': BUCKET, 'Name': image_key}},
        MinConfidence=70
    )

    labels = response.get("CustomLabels", [])

    if labels:
        disease = labels[0]["Name"]
    else:
        disease = "healthy"

    return {"disease": disease}