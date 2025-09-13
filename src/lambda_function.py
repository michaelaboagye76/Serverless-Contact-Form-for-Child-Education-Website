import boto3
import os
import json

ses = boto3.client('ses')

def lambda_handler(event, context):
    body = json.loads(event["body"])
    name = body.get("name")
    email = body.get("email")
    message = body.get("message")

    ses.send_email(
        Source=os.environ["SOURCE_EMAIL"],
        Destination={"ToAddresses": [os.environ["DESTINATION_EMAIL"]]},
        Message={
            "Subject": {"Data": f"Contact Form: {name}"},
            "Body": {
                "Text": {"Data": f"From: {name} <{email}>\n\n{message}"}
            }
        },
        ReplyToAddresses=[email]
    )

    return {
        "statusCode": 200,
        "headers": {"Access-Control-Allow-Origin": "*"},
        "body": json.dumps({"message": "Form submitted successfully"})
    }
