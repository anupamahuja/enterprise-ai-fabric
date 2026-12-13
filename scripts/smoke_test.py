#!/usr/bin/env python3
"""Upload, read and remove a synthetic event in the Phase 1 S3 bucket."""
import argparse
import json
import uuid
from datetime import datetime, timezone

import boto3

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--bucket", required=True)
    parser.add_argument("--region", default="eu-central-1")
    args = parser.parse_args()
    s3 = boto3.client("s3", region_name=args.region)
    key = f"smoke-tests/{uuid.uuid4()}.json"
    payload = {
        "event_id": str(uuid.uuid4()),
        "domain": "manufacturing",
        "event_type": "equipment_health_check",
        "status": "synthetic",
        "event_time": datetime.now(timezone.utc).isoformat(),
        "metrics": {"temperature_c": 68.4, "vibration_mm_s": 2.1},
    }
    try:
        s3.put_object(Bucket=args.bucket, Key=key,
                      Body=json.dumps(payload).encode("utf-8"),
                      ContentType="application/json",
                      ServerSideEncryption="AES256")
        response = s3.get_object(Bucket=args.bucket, Key=key)
        actual = json.loads(response["Body"].read().decode("utf-8"))
        if actual != payload:
            raise RuntimeError("Read-back payload did not match.")
        print(f"PASS: s3://{args.bucket}/{key}")
    finally:
        s3.delete_object(Bucket=args.bucket, Key=key)

if __name__ == "__main__":
    main()
