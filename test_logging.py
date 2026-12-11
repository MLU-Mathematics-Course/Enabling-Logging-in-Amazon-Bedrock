

import boto3
import json

# Initialize Amazon Bedrock Runtime client
bedrock_runtime = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-west-2"
)

# Foundation model
model_id = "amazon.nova-lite-v1:0"

# Original test prompt from Lesson 3
prompt = "Write an article about the fictional planet Foobar."

# Invoke the foundation model using Converse API
response = bedrock_runtime.converse(
    modelId=model_id,
    messages=[
        {
            "role": "user",
            "content": [{"text": prompt}]
        }
    ],
    inferenceConfig={
        "maxTokens": 512,
        "temperature": 0.7,
        "topP": 0.9
    }
)

# Display test results
print("Bedrock model invocation successful.")

print("\nModel ID:", model_id)
print("Request ID:", response["ResponseMetadata"]["RequestId"])
print("HTTP Status:", response["ResponseMetadata"]["HTTPStatusCode"])

print("\nInput prompt:")
print(prompt)

print("\nGenerated response:")
print(response["output"]["message"]["content"][0]["text"])

print("\nToken usage:")
print(json.dumps(response["usage"], indent=4))

print("\nFull response:")
print(json.dumps(response, indent=4, default=str))

print("\nCheck CloudWatch and S3 for invocation logs.")

