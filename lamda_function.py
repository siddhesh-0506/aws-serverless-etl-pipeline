import json
import boto3
import csv

s3 = boto3.client('s3')

def lambda_handler(event, context):
    source_bucket = event['Records'][0]['s3']['bucket']['name']
    file_key = event['Records'][0]['s3']['object']['key']

    response = s3.get_object(Bucket=source_bucket, Key=file_key)
    content = response['Body'].read().decode('utf-8').splitlines()

    reader = csv.reader(content)
    processed_data = []

    for row in reader:
        processed_data.append([item.strip().upper() for item in row])

    output_key = "processed-" + file_key

    s3.put_object(
        Bucket="siddhesh-processed-data-bucket-20230802082",
        Key=output_key,
        Body="\n".join([",".join(row) for row in processed_data])
    )

    return {
        'statusCode': 200,
        'body': 'ETL complete'
    }