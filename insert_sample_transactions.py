
import duckdb
from decimal import Decimal

# Connect to our FinStream NG database
con = duckdb.connect("finstream.duckdb")

# Check whether the table already contains records
existing_records = con.execute("""
    SELECT COUNT(*) FROM raw_transactions
""").fetchone()[0]

if existing_records > 0:
    print("The table already contains records. No new samples inserted.")

else:
    # Prepare five simulated Nigerian fintech transactions
    transactions = [
        (
            "TXN001", "CUS001", "Funds Transfer",
            Decimal("25000.00"), "NGN", "Mobile App",
            "Successful", "2026-12-29 09:15:00",
            "Ikeja", "Lagos", None, "2026-12-29 09:15:02"
        ),
        (
            "TXN002", "CUS002", "Airtime Purchase",
            Decimal("1500.00"), "NGN", "USSD",
            "Successful", "2026-12-29 09:18:00",
            "Wuse", "FCT", None, "2026-12-29 09:18:01"
        ),
        (
            "TXN003", "CUS003", "Bill Payment",
            Decimal("12000.00"), "NGN", "Web",
            "Failed", "2026-12-29 09:20:00",
            "Port Harcourt", "Rivers", "Insufficient Balance",
            "2026-12-29 09:20:02"
        ),
        (
            "TXN004", "CUS001", "Merchant Payment",
            Decimal("8500.00"), "NGN", "POS",
            "Successful", "2026-12-29 09:25:00",
            "Ikeja", "Lagos", None, "2026-12-29 09:25:01"
        ),
        (
            "TXN005", "CUS004", "Cash Withdrawal",
            Decimal("5000.00"), "NGN", "POS",
            "Pending", "2026-12-29 09:30:00",
            "Ibadan", "Oyo", None, "2026-12-29 09:30:02"
        )
    ]

    # Insert the records into DuckDB
    con.executemany("""
        INSERT INTO raw_transactions VALUES (
            ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
        )
    """, transactions)

    print("Five sample transactions inserted successfully!")

# Display all transactions currently in the table
result = con.execute("""
    SELECT * FROM raw_transactions
    ORDER BY transaction_timestamp
""").fetchdf()

print(result)

# Close the database connection
con.close()
