
import duckdb
import random

from faker import Faker
from datetime import datetime

fake = Faker()

con = duckdb.connect("finstream.duckdb")

# Give this batch a stable identifier
batch_id = "BATCH-001"

transaction_types = [
    "Funds Transfer",
    "Airtime Purchase",
    "Bill Payment",
    "Cash Withdrawal",
    "Merchant Payment"
]

channels = ["Mobile App", "USSD", "POS", "Web"]

locations = [
    ("Ikeja", "Lagos"),
    ("Lekki", "Lagos"),
    ("Wuse", "FCT"),
    ("Port Harcourt", "Rivers"),
    ("Ibadan", "Oyo"),
    ("Kano", "Kano"),
    ("Benin City", "Edo"),
    ("Enugu", "Enugu"),
    ("Warri", "Delta")
]

statuses = ["Successful", "Failed", "Pending"]
status_weights = [85, 10, 5]

failure_reasons = [
    "Insufficient Balance",
    "Network Error",
    "Transaction Timeout",
    "Bank Service Unavailable"
]

# Record the number of rows before ingestion
before_count = con.execute("""
    SELECT COUNT(*) FROM raw_transactions
""").fetchone()[0]

# Generate a batch with stable transaction IDs
for i in range(20):

    transaction_id = f"TXN-{batch_id}-{i + 1:03d}"

    customer_id = f"CUS{random.randint(1, 1000):05d}"

    transaction_type = random.choice(transaction_types)
    channel = random.choice(channels)
    location, state = random.choice(locations)

    amount = random.randint(500, 500000)

    transaction_status = random.choices(
        statuses,
        weights=status_weights,
        k=1
    )[0]

    if transaction_status == "Failed":
        failure_reason = random.choice(failure_reasons)
    else:
        failure_reason = None

    transaction_timestamp = fake.date_time_between(
        start_date="-7d",
        end_date="now"
    )

    created_at = datetime.now()

    # Insert only if this transaction ID does not exist
    con.execute("""
        INSERT INTO raw_transactions (
            transaction_id,
            customer_id,
            transaction_type,
            amount,
            currency,
            channel,
            transaction_status,
            transaction_timestamp,
            location,
            state,
            failure_reason,
            created_at
        )
        SELECT ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
        WHERE NOT EXISTS (
            SELECT 1
            FROM raw_transactions
            WHERE transaction_id = ?
        )
    """, (
        transaction_id,
        customer_id,
        transaction_type,
        amount,
        "NGN",
        channel,
        transaction_status,
        transaction_timestamp,
        location,
        state,
        failure_reason,
        created_at,
        transaction_id
    ))

# Count records after ingestion
after_count = con.execute("""
    SELECT COUNT(*) FROM raw_transactions
""").fetchone()[0]

inserted_count = after_count - before_count

print("IDEMPOTENT INGESTION REPORT")
print("---------------------------")
print("Records before ingestion:", before_count)
print("Records after ingestion:", after_count)
print("New records inserted:", inserted_count)
print("Existing records skipped:", 20 - inserted_count)

con.close()
