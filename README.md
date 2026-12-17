# AWS End-to-End Stock Market Data Engineering Pipeline

## Project Overview

This project demonstrates an end-to-end AWS Data Engineering pipeline that extracts stock market data from Yahoo Finance, stores raw data in Amazon S3, performs data transformation using Python, and stores processed datasets for downstream analytics.

The pipeline uses Docker to containerize Python applications and AWS Batch with AWS Fargate to execute data processing workloads. AWS CloudWatch, EventBridge, and SNS provide monitoring and failure notifications.

## Architecture

**Data Flow:**

Yahoo Finance API → Python Data Ingestion → Amazon S3 (Raw) → Python Transformation → Amazon S3 (Processed)

**Execution & Monitoring:**

Docker → Amazon ECR → AWS Batch → AWS Fargate

AWS Secrets Manager → Secure API Credentials

Amazon CloudWatch → EventBridge → Amazon SNS → Email Notifications

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data extraction and transformation |
| Yahoo Finance API | Financial data source |
| Amazon S3 | Raw and processed data storage |
| AWS Batch | Batch job execution |
| AWS Fargate | Serverless compute |
| Docker | Application containerization |
| Amazon ECR | Docker image repository |
| AWS Secrets Manager | Secure credential storage |
| AWS IAM | Identity and access management |
| Amazon CloudWatch | Logging and monitoring |
| Amazon EventBridge | Failure event detection |
| Amazon SNS | Email notifications |

## Project Workflow

### 1. Data Extraction
- Connect to Yahoo Finance using Python.
- Retrieve financial information for configured stock symbols.
- Manage API credentials securely through AWS Secrets Manager.

### 2. Raw Data Ingestion
- Write extracted financial data into an Amazon S3 raw data location.
- Maintain separation between raw and transformed datasets.

### 3. Data Transformation
- Read raw datasets from Amazon S3.
- Perform data cleaning and transformation using Python.
- Write processed datasets into a separate S3 location.

### 4. Docker Containerization
- Package Python scripts and application dependencies into a Docker image.
- Build and validate the container image.
- Push the image to Amazon Elastic Container Registry (ECR).

### 5. AWS Batch Deployment
Configure AWS Batch using:
- Compute Environment: AWS Fargate.
- Job Definition: Container image, execution parameters and environment variables.
- Job Queue: Connects jobs with the compute environment.
- Job Submission: Executes the containerized data processing workload.

### 6. Monitoring and Failure Notifications
- Capture job execution logs using Amazon CloudWatch.
- Configure an EventBridge rule to detect failed AWS Batch jobs.
- Publish failure events to an Amazon SNS topic.
- Receive email notifications when a job fails.

## Security Implementation

- Store sensitive API credentials in AWS Secrets Manager.
- Use IAM roles and policies to control access to AWS services.
- Avoid hardcoding sensitive credentials in application code.
- Follow least-privilege access principles when configuring permissions.

## Key Engineering Concepts Demonstrated

- REST API-based data ingestion.
- ETL pipeline development using Python.
- Raw and processed data separation.
- AWS cloud storage architecture.
- Docker containerization.
- Container registry management.
- Serverless batch processing using AWS Fargate.
- AWS IAM and secrets management.
- Cloud monitoring and failure notifications.
- Event-driven error handling.

## Prerequisites

- AWS Account
- AWS CLI
- Docker
- Python 3
- Yahoo Finance API credentials (as required by the implementation)
- IAM permissions for the required AWS services

## Deployment Overview

1. Configure AWS CLI credentials.
2. Create the required S3 buckets and raw/processed locations.
3. Configure AWS Secrets Manager.
4. Develop and test Python ingestion and transformation scripts.
5. Create the Docker image.
6. Push the Docker image to Amazon ECR.
7. Configure AWS Batch compute environment, job definition and job queue.
8. Submit the Batch job and validate execution.
9. Configure CloudWatch, EventBridge and SNS for failure notifications.

## Expected Outcome

An automated, containerized batch data processing solution that:

- Extracts stock market data from an external source.
- Stores raw data in Amazon S3.
- Transforms and stores processed datasets.
- Executes workloads through AWS Batch and Fargate.
- Secures credentials using AWS Secrets Manager.
- Monitors job execution and provides failure notifications.

## Learning Outcomes

This project provides practical experience in designing and implementing cloud-based data pipelines using Python, Docker and AWS services. It demonstrates the complete workflow from data ingestion and transformation to deployment, monitoring and operational error handling.

