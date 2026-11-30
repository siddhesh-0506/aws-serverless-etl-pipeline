import csv
import io
import os
from urllib.parse import unquote_plus

import boto3

s3 = boto3.client("s3")


def lambda_handler(event, context):
    record = event["Records"][0]["s3"]
    bucket = record["bucket"]["name"]
    key = unquote_plus(record["object"]["key"])

    body = s3.get_object(Bucket=bucket, Key=key)["Body"].read().decode("utf-8-sig")
    rows = [r for r in csv.reader(io.StringIO(body, newline="")) if any(c.strip() for c in r)]

    if not rows:
        raise ValueError("CSV is empty")
    if any(len(r) != len(rows[0]) for r in rows):
        raise ValueError("Rows have inconsistent column counts")

    out = io.StringIO()
    csv.writer(out).writerows([[c.strip().upper() for c in r] for r in rows])

    s3.put_object(Bucket=os.environ["PROCESSED_BUCKET"], Key="processed-" + key, Body=out.getvalue())
    return {"statusCode": 200, "body": "ETL complete"}
