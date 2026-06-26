"""
Lambda – Glue Job Trigger
Triggered by CloudWatch Events (schedule) or S3 event notification.
Starts the two Glue ETL jobs in sequence: Bronze→Silver, then Silver→Gold.

Environment variables:
  GLUE_JOB_BRONZE_SILVER  – Glue job name for Bronze→Silver
  GLUE_JOB_SILVER_GOLD    – Glue job name for Silver→Gold
"""

import os
import json
import logging
import boto3
import time

logger = logging.getLogger()
logger.setLevel(logging.INFO)

glue = boto3.client("glue")

JOB_BS = os.environ["GLUE_JOB_BRONZE_SILVER"]
JOB_SG = os.environ["GLUE_JOB_SILVER_GOLD"]


def start_and_wait(job_name: str, args: dict = None) -> str:
    kwargs = {"JobName": job_name}
    if args:
        kwargs["Arguments"] = args
    run = glue.start_job_run(**kwargs)
    run_id = run["JobRunId"]
    logger.info(f"Started Glue job '{job_name}' → run {run_id}")

    while True:
        status = glue.get_job_run(JobName=job_name, RunId=run_id)["JobRun"]["JobRunState"]
        logger.info(f"  {job_name} status: {status}")
        if status in ("SUCCEEDED",):
            return run_id
        if status in ("FAILED", "ERROR", "TIMEOUT", "STOPPED"):
            raise RuntimeError(f"Glue job '{job_name}' ended with status: {status}")
        time.sleep(30)


def lambda_handler(event, context):
    logger.info("Triggering ETL pipeline …")
    try:
        run1 = start_and_wait(JOB_BS)
        logger.info(f"Bronze→Silver complete (run {run1}). Starting Silver→Gold …")
        run2 = start_and_wait(JOB_SG)
        logger.info(f"Silver→Gold complete (run {run2}).")
        return {"statusCode": 200, "body": json.dumps({"bronze_silver": run1, "silver_gold": run2})}
    except RuntimeError as exc:
        logger.error(str(exc))
        return {"statusCode": 500, "body": str(exc)}
