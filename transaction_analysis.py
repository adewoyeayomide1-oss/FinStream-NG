
import duckdb

# Connect to our FinStream NG database
con = duckdb.connect("finstream.duckdb")

# 1. Count all transactions
total_transactions = con.execute("""
    SELECT COUNT(*)
    FROM raw_transactions
""").fetchone()[0]

print("Total transactions:", total_transactions)


# 2. Calculate total transaction value
total_value = con.execute("""
    SELECT SUM(amount)
    FROM raw_transactions
""").fetchone()[0]

print("Total transaction value: ₦", total_value)


# 3. Count transactions by status
status_summary = con.execute("""
    SELECT
        transaction_status,
        COUNT(*) AS number_of_transactions
    FROM raw_transactions
    GROUP BY transaction_status
    ORDER BY number_of_transactions DESC
""").fetchdf()

print("\nTransaction status summary:")
print(status_summary)


# 4. Count transactions by channel
channel_summary = con.execute("""
    SELECT
        channel,
        COUNT(*) AS number_of_transactions
    FROM raw_transactions
    GROUP BY channel
    ORDER BY number_of_transactions DESC
""").fetchdf()

print("\nTransaction channel summary:")
print(channel_summary)


# Close database connection
con.close()
