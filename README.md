

# Serverless Contact Form for Child Education Website

This project is a simple serverless contact form integrated into a static website focused on child education.
It uses AWS Lambda, API Gateway, SES, and S3 for a secure, scalable, and low-maintenance backend.

---

## Features

* Static frontend hosted on Amazon S3 (with optional CloudFront).
* Serverless backend using AWS Lambda.
* Email delivery powered by Amazon Simple Email Service (SES).
* CORS-enabled API via Amazon API Gateway.
* A child education–themed landing page with introductory text.
* A gradient background design (separate CSS file).

---

## Architecture

1. **Frontend**:

   * A static HTML page with a contact form.
   * Styled using a `styles.css` file with a gradient background.
   * Deployed to an S3 bucket configured for static website hosting.

2. **Backend**:

   * AWS API Gateway provides a public HTTPS endpoint for the form.
   * AWS Lambda processes incoming form data and sends emails via SES.
   * Amazon SES sends the email from a verified domain or email address.

---

## Project Structure

```
.
├── index.html        # Main webpage (child education themed)
├── styles.css        # Gradient background + form styling
└── README.md         # Project documentation
```

---

## Deployment Steps

### 1. Frontend (Static Website)

* Upload `index.html` and `styles.css` to an S3 bucket.
* Enable Static Website Hosting.
* (Optional) Use CloudFront for HTTPS and caching.

### 2. Backend (Lambda + SES)


   ```python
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

   ```

2. Configure environment variables:

   * `SOURCE_EMAIL` → Verified SES sender email.
   * `DESTINATION_EMAIL` → Email to receive messages.

3. Attach IAM Policy to Lambda role (minimal SES permissions):

   ```json
   {
     "Version": "2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Action": "ses:SendEmail",
         "Resource": "*"
       }
     ]
   }
   ```

4. Deploy Lambda behind an API Gateway (POST `/contact`).

   * Enable CORS (`*` origin for testing, restrict in production).

---

## Testing

* Open the S3 website URL.
* Fill in the contact form.
* You should receive an email at the destination inbox.
* The frontend will display “Message sent!” upon success.

---

## Frontend Design

* Gradient background using `styles.css`.
* Child education text introducing the mission of Bright Minds Education.
* Responsive, centered contact form.

---

## Future Improvements

* Add form validation (e.g., block disposable emails).
* Connect to DynamoDB for message logging.
* Add reCAPTCHA to prevent spam.
* Deploy via Terraform or AWS SAM for automation.

---