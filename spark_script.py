import json
import os
import time
from datetime import datetime, timezone

import boto3
from botocore.exceptions import BotoCoreError, ClientError, NoCredentialsError
import requests


def debug_credentials():
    try:
        session = boto3.Session()
        credentials = session.get_credentials()
        if credentials:
            print("AWS Credentials Found")
            print("Access Key:", credentials.access_key)
        else:
            print("No AWS Credentials Found")
    except Exception as e:
        print(f"Error Debugging Credentials: {e}")


# Function to fetch secret from AWS Secrets Manager
def fetch_secret(secret_name):
    try:
        client = boto3.client("secretsmanager")
        response = client.get_secret_value(SecretId=secret_name)
        return json.loads(response["SecretString"])
    except ClientError as e:
        print(f"Error Fetching Secret: {e}")
        raise
    except Exception as e:
        print(f"Unexpected error fetching secret: {e}")
        raise


# Function to fetch data from Yahoo Finance API
def fetch_stock_details(symbols, api_key, retries=3):
    url = f"https://yfapi.net/v6/finance/quote?region=US&lang=en&symbols={','.join(symbols)}"
    headers = {"X-API-KEY": api_key}

    for attempt in range(retries):
        try:
            response = requests.get(url, headers=headers, timeout=10)
            print("API Response Status:", response.status_code)

            if response.status_code == 429:
                wait_time = 2**attempt
                print(f"Rate limit hit. Retrying in {wait_time} seconds...")
                time.sleep(wait_time)
                continue

            response.raise_for_status()
            return response.json()

        except requests.exceptions.HTTPError as e:
            print(f"HTTP error: {e}")
            if attempt == retries - 1:
                raise
        except Exception as e:
            print(f"Error Fetching Stock Data: {e}")
            if attempt == retries - 1:
                raise

    raise RuntimeError("Failed to fetch stock data after maximum retries.")


# Function to write data into S3
def write_to_s3(bucket_name, data, key_prefix):
    try:
        s3 = boto3.client("s3")
        timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d_%H-%M-%S")
        clean_prefix = key_prefix.rstrip("/")
        key = f"{clean_prefix}/stock_data_{timestamp}.json"

        s3.put_object(
            Bucket=bucket_name,
            Key=key,
            Body=json.dumps(data, indent=2),
            ContentType="application/json",
        )
        print(f"Data successfully written to S3: {bucket_name}/{key}")

    except BotoCoreError as e:
        print(f"Error while writing to S3: {e}")
        raise
    except Exception as e:
        print(f"Unexpected error while writing to S3: {e}")
        raise


# Main Function
if __name__ == "__main__":
    debug_credentials()

    secret_name = os.getenv("SECRET_NAME", "Yahoo_Finance_Api")
    bucket_name = os.getenv("S3_BUCKET_NAME", "yahoo-finance-data-project")
    symbols = os.getenv("STOCK_SYMBOLS", "AAPL,MSFT,GOOGL").split(",")

    try:
        secrets = fetch_secret(secret_name)
        api_key = secrets["Yahoo_finance_API_key"]

        stock_data = fetch_stock_details(symbols, api_key)
        write_to_s3(bucket_name, stock_data, "raw")

        print("Stock data ingestion completed successfully.")

    except NoCredentialsError:
        print("AWS credentials not found.")
        raise
    except Exception as e:
        print(f"An error occurred: {e}")
        raise



