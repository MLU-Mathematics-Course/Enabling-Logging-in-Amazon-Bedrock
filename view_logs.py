
import boto3
import os
import json
from botocore.exceptions import ClientError

# AWS configuration
REGION = "us-west-2"
LOG_GROUP = "/my/amazon/bedrock/logs"
LOG_STREAM = "aws/bedrock/modelinvocations"
BUCKET_NAME = os.environ["LOGGINGBUCKETNAME"]

# AWS clients
cloudwatch = boto3.client("logs", region_name=REGION)
s3 = boto3.client("s3", region_name=REGION)


# Retrieve CloudWatch invocation logs
print("\n=== CLOUDWATCH INVOCATION LOGS ===")

try:
    paginator = cloudwatch.get_paginator("filter_log_events")
    event_count = 0

    for page in paginator.paginate(
        logGroupName=LOG_GROUP,
        logStreamNames=[LOG_STREAM]
    ):
        for event in page.get("events", []):
            event_count += 1

            print(f"\nEvent {event_count}")
            print(f"Log stream: {event['logStreamName']}")

            try:
                message = json.loads(event["message"])
                print(json.dumps(message, indent=4))
            except json.JSONDecodeError:
                print(event["message"])

    print(f"\nCloudWatch events retrieved: {event_count}")

    if event_count == 0:
        print("No log events found.")

except ClientError as error:
    print(f"CloudWatch error: {error}")


# Retrieve Amazon S3 invocation log listings
print("\n=== AMAZON S3 INVOCATION LOGS ===")

prefixes = [
    "amazon_bedrock_logs/",
    "amazon_bedrock_large_data_delivery/"
]

try:
    paginator = s3.get_paginator("list_objects_v2")

    for prefix in prefixes:
        print(f"\nLogging prefix: {prefix}")
        object_count = 0

        for page in paginator.paginate(
            Bucket=BUCKET_NAME,
            Prefix=prefix
        ):
            for obj in page.get("Contents", []):
                object_count += 1

                print(f"\nObject: {obj['Key']}")
                print(f"Size: {obj['Size']} bytes")
                print(f"Last modified: {obj['LastModified']}")

        print(f"\nObjects retrieved: {object_count}")

except ClientError as error:
    print(f"S3 error: {error}")

print("\nLog inspection complete.")
