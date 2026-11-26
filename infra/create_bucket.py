""" Create the data-lake bucket in MinIO if it doesn't exist (idempotent)."""
import os

import boto3
from botocore.exceptions import ClientError
from dotenv import load_dotenv

load_dotenv()

s3 = boto3.client(
        "s3",
        endpoint_url=os.environ["S3_ENDPOINT_URL"],
        aws_access_key_id=os.environ["S3_ACCESS_KEY"],
        aws_secret_access_key=os.environ["S3_SECRET_KEY"],
        region_name="us-east-1",
        )

bucket = os.environ["LAKE_BUCKET"]
try:
    s3.head_bucket(Bucket=bucket)
    print(f"Bucket '{bucket}' already exists")
except ClientError as e:
    if e.response["Error"]["Code"] in ("404", "NoSuchBucket"):
        s3.create_bucket(Bucket=bucket)
        print(f"Bucket '{bucket}' created")
    else:
        raise

print("Buckets:", [b["Name"] for b in s3.list_buckets()["Buckets"]])
    
