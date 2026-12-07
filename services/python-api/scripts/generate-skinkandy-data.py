from faker import Faker
from random import randint, choice
import json
import shutil
import subprocess
import uuid

fake = Faker()
output_file = "sales.jsonl"
s3_bucket = "tailwind-landing-page-skinkandy-data-715831355634"
s3_key = "skinkandy-test-data/bronze/latest/sales.jsonl"

products = [
    "NOSE001",
    "EAR001",
    "BARBELL001",
    "RING001"
]

stores = [
    "SUN001",
    "BRI001",
    "SYD001"
]

with open(output_file, "w") as f:
    for _ in range(10000):
        record = {
            "event_id": str(uuid.uuid4()),
            "event_type": "sale",
            "timestamp": fake.iso8601(),
            "store_id": choice(stores),
            "product_id": choice(products),
            "quantity": randint(1, 5),
            "amount": round(randint(10, 100), 2)
        }

        f.write(json.dumps(record))
        f.write("\n")

aws_cli = shutil.which("aws")
if aws_cli is None:
    raise RuntimeError("AWS CLI is required to upload the generated data to S3.")

s3_uri = f"s3://{s3_bucket}/{s3_key}"
subprocess.run(
    [aws_cli, "s3", "cp", output_file, s3_uri, "--region", "ap-southeast-2"],
    check=True,
)
print(f"Uploaded generated data to {s3_uri}")
print("The Gold transform will run asynchronously from the S3 object-created event.")