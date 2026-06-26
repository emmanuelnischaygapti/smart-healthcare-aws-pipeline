"""
Lambda – Data Ingestion
Triggered by S3 PutObject on the Bronze bucket or on a schedule.
Reads source CSV/JSON and puts records into Kinesis Data Firehose.

Environment variables (set in Lambda console):
  FIREHOSE_STREAM_NAME  – e.g. "healthcare-delivery-stream"
  SOURCE_BUCKET         – e.g. "healthcare-datalake-bronze"
"""

import json
import os
import boto3
import csv
import io
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

firehose = boto3.client("firehose")
s3 = boto3.client("s3")

STREAM  = os.environ["FIREHOSE_STREAM_NAME"]
BATCH   = 500   # Firehose PutRecordBatch max = 500


def put_batch(records):
    """Send a list of dict records to Firehose in batches of BATCH."""
    for i in range(0, len(records), BATCH):
        chunk = records[i : i + BATCH]
        entries = [{"Data": (json.dumps(r) + "\n").encode()} for r in chunk]
        resp = firehose.put_record_batch(
            DeliveryStreamName=STREAM,
            Records=entries,
        )
        failed = resp.get("FailedPutCount", 0)
        if failed:
            logger.warning(f"{failed} records failed in batch starting at {i}")


def process_csv(body: str) -> list:
    reader = csv.DictReader(io.StringIO(body))
    return list(reader)


def process_json(body: str) -> list:
    data = json.loads(body)
    return data if isinstance(data, list) else [data]


def process_ndjson(body: str) -> list:
    return [json.loads(line) for line in body.strip().splitlines() if line]


def lambda_handler(event, context):
    for record in event.get("Records", []):
        bucket = record["s3"]["bucket"]["name"]
        key    = record["s3"]["object"]["key"]
        logger.info(f"Processing s3://{bucket}/{key}")

        obj  = s3.get_object(Bucket=bucket, Key=key)
        body = obj["Body"].read().decode("utf-8")

        if key.endswith(".csv"):
            rows = process_csv(body)
        elif key.endswith("_ndjson.json"):
            rows = process_ndjson(body)
        elif key.endswith(".json"):
            rows = process_json(body)
        else:
            logger.warning(f"Unknown file type for key {key}, skipping.")
            continue

        put_batch(rows)
        logger.info(f"Sent {len(rows)} records to Firehose stream '{STREAM}'")

    return {"statusCode": 200, "body": "Ingestion complete"}
