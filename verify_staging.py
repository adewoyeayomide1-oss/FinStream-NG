
import duckdb

# Connect to FinStream NG database
con = duckdb.connect("finstream.duckdb")

# Perform staging quality checks
result = con.execute("""
    SELECT

        COUNT(*) AS total_records,

        COUNT(DISTINCT transaction_id)
            AS unique_transactions,

        COUNT(*) FILTER (
            WHERE transaction_id IS NULL
            OR TRIM(transaction_id) = ''
        ) AS missing_transaction_ids,

        COUNT(*) FILTER (
            WHERE customer_id IS NULL
            OR TRIM(customer_id) = ''
        ) AS missing_customer_ids,

        COUNT(*) - COUNT(DISTINCT transaction_id)
            AS duplicate_difference,

        COUNT(*) FILTER (
            WHERE amount IS NULL OR amount <= 0
        ) AS invalid_amounts,

        COUNT(*) FILTER (
            WHERE transaction_status NOT IN
            ('Successful', 'Failed', 'Pending')
            OR transaction_status IS NULL
        ) AS invalid_statuses,

        COUNT(*) FILTER (
            WHERE channel NOT IN
            ('Mobile App', 'USSD', 'POS', 'Web')
            OR channel IS NULL
        ) AS invalid_channels,

        COUNT(*) FILTER (
            WHERE transaction_timestamp IS NULL
        ) AS missing_timestamps,

        ROUND(SUM(amount), 2)
            AS total_transaction_value

    FROM stg_transactions
""").fetchdf()

print("\nFINSTREAM NG - STAGING QUALITY REPORT")
print("=" * 45)
print(result.to_string(index=False))

# Check transaction distribution
status_summary = con.execute("""
    SELECT
        transaction_status,
        COUNT(*) AS transaction_count,
        ROUND(SUM(amount), 2) AS total_value

    FROM stg_transactions

    GROUP BY transaction_status

    ORDER BY transaction_count DESC
""").fetchdf()

print("\nTRANSACTION STATUS SUMMARY")
print("=" * 45)
print(status_summary.to_string(index=False))

con.close()
