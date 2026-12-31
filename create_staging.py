
import duckdb

# Connect to our FinStream NG database
con = duckdb.connect("finstream.duckdb")

# Create or refresh the staging table
con.execute("""
    CREATE OR REPLACE TABLE stg_transactions AS

    SELECT
        TRIM(transaction_id) AS transaction_id,
        TRIM(customer_id) AS customer_id,
        TRIM(transaction_type) AS transaction_type,
        amount,
        UPPER(TRIM(currency)) AS currency,
        TRIM(channel) AS channel,
        TRIM(transaction_status) AS transaction_status,
        transaction_timestamp,
        TRIM(location) AS location,
        TRIM(state) AS state,
        NULLIF(TRIM(failure_reason), '') AS failure_reason,
        created_at

    FROM raw_transactions

    WHERE
        transaction_id IS NOT NULL
        AND TRIM(transaction_id) <> ''

        AND customer_id IS NOT NULL
        AND TRIM(customer_id) <> ''

        AND amount IS NOT NULL
        AND amount > 0

        AND transaction_type IN (
            'Funds Transfer',
            'Airtime Purchase',
            'Bill Payment',
            'Cash Withdrawal',
            'Merchant Payment'
        )

        AND channel IN (
            'Mobile App',
            'USSD',
            'POS',
            'Web'
        )

        AND transaction_status IN (
            'Successful',
            'Failed',
            'Pending'
        )

        AND transaction_timestamp IS NOT NULL

    QUALIFY ROW_NUMBER() OVER (
        PARTITION BY TRIM(transaction_id)
        ORDER BY created_at DESC
    ) = 1
""")

# Count records in the staging table
staging_count = con.execute("""
    SELECT COUNT(*)
    FROM stg_transactions
""").fetchone()[0]

print("STAGING TABLE CREATED SUCCESSFULLY")
print("-----------------------------------")
print("Records in staging:", staging_count)

# Display a sample of the staged records
sample = con.execute("""
    SELECT *
    FROM stg_transactions
    ORDER BY transaction_timestamp
    LIMIT 5
""").fetchdf()

print("\nSample staged transactions:")
print(sample)

# Close database connection
con.close()
