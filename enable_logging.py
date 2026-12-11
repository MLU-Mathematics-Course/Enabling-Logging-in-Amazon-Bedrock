
import boto3
import json
import os

# Initialize Amazon Bedrock client
bedrock = boto3.client(
    service_name="bedrock",
    region_name="us-west-2"
)

# CloudWatch log group
log_group_name = "/my/amazon/bedrock/logs"

# Retrieve exported environment variables
role_arn = os.environ["LOGGINGROLEARN"]
bucket_name = os.environ["LOGGINGBUCKETNAME"]

# Configure model invocation logging
loggingConfig = {
    "cloudWatchConfig": {
        "logGroupName": log_group_name,
        "roleArn": role_arn,
        "largeDataDeliveryS3Config": {
            "bucketName": bucket_name,
            "keyPrefix": "amazon_bedrock_large_data_delivery"
        }
    },
    "s3Config": {
        "bucketName": bucket_name,
        "keyPrefix": "amazon_bedrock_logs"
    },
    "textDataDeliveryEnabled": True
}

# Apply logging configuration
bedrock.put_model_invocation_logging_configuration(
    loggingConfig=loggingConfig
)

print("Bedrock invocation logging successfully enabled.")

# Retrieve and verify logging configuration
response = bedrock.get_model_invocation_logging_configuration()

print("\nCurrent logging configuration:")
print(json.dumps(response, indent=4, default=str))
