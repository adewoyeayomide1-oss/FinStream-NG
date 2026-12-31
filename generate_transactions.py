
import duckdb
import random
import uuid

from faker import Faker
from datetime import datetime

# Initialise Faker
fake = Faker()

# Connect to our database
con = duckdb.connect("finstream.duckdb")


# Possible transaction types
transaction_types = [
    "Funds Transfer",
    "Airtime Purchase",
    "Bill Payment",
    "Cash Withdrawal",
    "Merchant Payment"
]


# Possible transaction channels
channels = [
    "Mobile App",
    "USSD",
    "POS",
    "Web"
]


# Define Nigerian locations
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


# Possible transaction statuses
statuses = ["Successful", "Failed", "Pending"]

status_weights = [85, 10, 5]


# Possible failure reasons
failure_reasons = [
    "Insufficient Balance",
    "Network Error",
    "Transaction Timeout",
    "Bank Service Unavailable"
]


# Generate 20 transactions
transactions = []

for i in range(20):

    # Generate a unique transaction ID
    transaction_id = f"TXN-{uuid.uuid4()}"

    # Generate a customer ID
    customer_id = f"CUS{random.randint(1, 1000):05d}"

    # Randomly select transaction details
    transaction_type = random.choice(transaction_types)

    channel = random.choice(channels)

    location, state = random.choice(locations)

    # Generate a transaction amount
    amount = random.randint(500, 500000)

    # Randomly assign transaction status using weights
    transaction_status = random.choices(
        statuses,
        weights=status_weights,
        k=1
    )[0]

    # Assign a failure reason only if the transaction failed
    if transaction_status == "Failed":
        failure_reason = random.choice(failure_reasons)
    else:
        failure_reason = None

    # Generate transaction timestamps
    transaction_timestamp = fake.date_time_between(
        start_date="-7d",
        end_date="now"
    )

    created_at = datetime.now()

    # Add the generated transaction to our list
    transactions.append((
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
        created_at
    ))


# Insert generated transactions into DuckDB
con.executemany("""
    INSERT INTO raw_transactions VALUES (
        ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
    )
""", transactions)


print("20 simulated transactions generated and inserted successfully!")

# Close database connection
con.close()
