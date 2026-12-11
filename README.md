# Enabling-Logging-in-Amazon-Bedrock
#Project three


# Enabling Logging in Amazon Bedrock

## Project Overview

This project demonstrates how to enable, configure, retrieve,
and analyze Amazon Bedrock model invocation logs using Amazon
CloudWatch and Amazon S3.

The project was developed using Python, Boto3, AWS CloudFormation,
and Amazon SageMaker.

## Learning Objectives

- Understand the importance of logging for compliance and debugging.
- Enable Amazon Bedrock model invocation logging.
- Configure CloudWatch and Amazon S3 as logging destinations.
- Configure IAM roles and permissions using AWS CloudFormation.
- Retrieve and analyze invocation logs programmatically.
- Review invocation logs through the AWS Management Console.

## AWS Services

- Amazon Bedrock
- Amazon CloudWatch
- Amazon S3
- AWS Identity and Access Management (IAM)
- AWS CloudFormation
- Amazon SageMaker

## Project Structure

```text
Enabling-Logging-in-Amazon-Bedrock/
├── cfn_role.yaml
├── enable_logging.py
├── test_logging.py
├── view_logs.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Architecture

```mermaid
flowchart TD
    A[Amazon SageMaker / Python] --> B[Amazon Bedrock]
    B --> C[Amazon CloudWatch]
    B --> D[Amazon S3]
    E[AWS CloudFormation] --> F[IAM Logging Role]
    F -. Logging Permissions .-> C
    C --> G[Log Retrieval and Analysis]
    D --> G
```

## Prerequisites

- AWS account
- Configured AWS credentials
- Python 3
- Appropriate IAM permissions
- Amazon S3 bucket
- CloudWatch log group
- Access to Amazon Nova Lite

## Installation

Clone the repository:

```bash
git clone https://github.com/MLU-Mathematics-Course/Enabling-Logging-in-Amazon-Bedrock.git

cd Enabling-Logging-in-Amazon-Bedrock

pip install -r requirements.txt
```

## Configuration

AWS Region:

```text
us-west-2
```

CloudWatch log group:

```text
/my/amazon/bedrock/logs
```

CloudWatch log stream:

```text
aws/bedrock/modelinvocations
```

Deploy the IAM logging role using `cfn_role.yaml`.

Configure the required environment variables using your own
S3 bucket name and deployed IAM logging role ARN:

```bash
export LOGGINGBUCKETNAME="your-bucket-name"
export LOGGINGROLEARN="your-logging-role-arn"
```

## Execution

### 1. Enable Bedrock Logging

```bash
python enable_logging.py
```

Configures Amazon CloudWatch and Amazon S3 as model
invocation logging destinations.

### 2. Test Model Invocation

```bash
python test_logging.py
```

Invokes Amazon Nova Lite using the Bedrock Converse API.

Model ID:

```text
amazon.nova-lite-v1:0
```

Test prompt:

```text
Write an article about the fictional planet Foobar.
```

### 3. Retrieve Invocation Logs

```bash
python view_logs.py
```

Retrieves CloudWatch log events using pagination and
lists invocation log objects stored in Amazon S3.

## Validation Results

Two successful model invocations were performed.

| Metric | Invocation 1 | Invocation 2 |
|---|---:|---:|
| Input tokens | 10 | 10 |
| Output tokens | 512 | 512 |
| Total tokens | 522 | 522 |
| Latency (ms) | 2421 | 3922 |
| CloudWatch delivery | Passed | Passed |
| S3 delivery | Passed | Passed |

Additional validation:

- IAM logging permission check passed.
- Three CloudWatch events retrieved programmatically.
- Two compressed S3 invocation log files delivered.
- Three S3 permission-check objects identified.
- Request and response data captured in CloudWatch.
- Token consumption and latency metrics captured.

S3 log delivery and object listing were verified.
Compressed S3 log contents and oversized payload delivery
were not independently tested.

## Security Considerations

- Use least-privilege IAM permissions.
- Do not commit AWS credentials or secrets.
- Use environment variables for resource configuration.
- Protect sensitive information contained in invocation logs.
- Configure appropriate log retention policies.
- Disable logging when no longer required to manage costs.

## Implementation Note

Amazon Nova Lite was used instead of the original
Amazon Titan Text Express model because the original
model was no longer available in the testing environment.

## Conclusion

This project successfully demonstrates Amazon Bedrock
model invocation logging, CloudWatch log retrieval,
Amazon S3 log delivery, and IAM-based access control.

The implementation provides visibility into model
requests, responses, token consumption, and performance
metrics for monitoring, debugging, and auditing.

## License

See the LICENSE file for licensing information.


