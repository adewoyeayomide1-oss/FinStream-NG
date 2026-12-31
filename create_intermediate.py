
import duckdb


con = duckdb.connect("finstream.duckdb")

# Create or refresh the intermediate table
con.execute("""
    CREATE OR REPLACE TABLE int_transactions AS

    SELECT

        transaction_id,
        customer_id,
        transaction_type,
        amount,
        currency,
        channel,
        transaction_status,
        transaction_timestamp,

        -- Extract transaction date
        CAST(transaction_timestamp AS DATE)
            AS transaction_date,

        -- Extract transaction hour
        EXTRACT(HOUR FROM transaction_timestamp)
            AS transaction_hour,

        -- Extract day of the week
        STRFTIME(transaction_timestamp, '%A')
            AS transaction_day,

        -- Transaction status indicators
        CASE
            WHEN transaction_status = 'Successful'
            THEN TRUE
            ELSE FALSE
        END AS is_successful,

        CASE
            WHEN transaction_status = 'Failed'
            THEN TRUE
            ELSE FALSE
        END AS is_failed,

        CASE
            WHEN transaction_status = 'Pending'
            THEN TRUE
            ELSE FALSE
        END AS is_pending,

        -- Amount attributable to each transaction status
        CASE
            WHEN transaction_status = 'Successful'
            THEN amount
            ELSE 0
        END AS successful_amount,

        CASE
            WHEN transaction_status = 'Failed'
            THEN amount
            ELSE 0
        END AS failed_amount,

        CASE
            WHEN transaction_status = 'Pending'
            THEN amount
            ELSE 0
        END AS pending_amount,

        location,
        state,
        failure_reason,
        created_at

    FROM stg_transactions
""")

# Count records in the intermediate table
result = con.execute("""
    SELECT COUNT(*)
    FROM int_transactions
""").fetchone()[0]

print("INTERMEDIATE TABLE CREATED SUCCESSFULLY")
print("---------------------------------------")
print("Records in intermediate:", result)

# Display sample records
sample = con.execute("""
    SELECT
        transaction_id,
        transaction_status,
        transaction_date,
        transaction_hour,
        transaction_day,
        is_successful,
        successful_amount,
        failed_amount,
        pending_amount

    FROM int_transactions

    LIMIT 5
""").fetchdf()

print("\nSAMPLE INTERMEDIATE TRANSACTIONS")
print("---------------------------------------")
print(sample.to_string(index=False))

con.close()
