
import duckdb

con = duckdb.connect("finstream.duckdb")

# Verify intermediate transaction data
result = con.execute("""
    SELECT

        COUNT(*) AS total_records,

        COUNT(DISTINCT transaction_id)
            AS unique_transactions,

        SUM(CASE WHEN is_successful THEN 1 ELSE 0 END)
            AS successful_transactions,

        SUM(CASE WHEN is_failed THEN 1 ELSE 0 END)
            AS failed_transactions,

        SUM(CASE WHEN is_pending THEN 1 ELSE 0 END)
            AS pending_transactions,

        ROUND(SUM(amount), 2)
            AS total_transaction_value,

        ROUND(SUM(successful_amount), 2)
            AS successful_transaction_value,

        ROUND(SUM(failed_amount), 2)
            AS failed_transaction_value,

        ROUND(SUM(pending_amount), 2)
            AS pending_transaction_value,

        COUNT(*) FILTER (
            WHERE
                CAST(is_successful AS INTEGER)
                + CAST(is_failed AS INTEGER)
                + CAST(is_pending AS INTEGER) <> 1
        ) AS invalid_status_flags,

        COUNT(*) FILTER (
            WHERE amount <>
                successful_amount
                + failed_amount
                + pending_amount
        ) AS amount_mismatches

    FROM int_transactions
""").fetchdf()

print("\nFINSTREAM NG - INTERMEDIATE QUALITY REPORT")
print("=" * 55)
print(result.to_string(index=False))

# Calculate transaction performance metrics
performance = con.execute("""
    SELECT

        COUNT(*) AS total_transactions,

        ROUND(
            AVG(CAST(is_successful AS INTEGER)) * 100,
            2
        ) AS success_rate,

        ROUND(
            AVG(CAST(is_failed AS INTEGER)) * 100,
            2
        ) AS failure_rate,

        ROUND(
            AVG(CAST(is_pending AS INTEGER)) * 100,
            2
        ) AS pending_rate,

        ROUND(
            SUM(successful_amount) /
            NULLIF(SUM(CASE
                WHEN is_successful THEN 1
                ELSE 0
            END), 0),
            2
        ) AS average_successful_transaction

    FROM int_transactions
""").fetchdf()

print("\nTRANSACTION PERFORMANCE METRICS")
print("=" * 55)
print(performance.to_string(index=False))

con.close()
