
import duckdb

# Connect to our database
con = duckdb.connect("finstream.duckdb")

# Check for missing transaction IDs
missing_ids = con.execute("""
    SELECT COUNT(*)
    FROM raw_transactions
    WHERE transaction_id IS NULL
""").fetchone()[0]

# Check for missing customer IDs
missing_customers = con.execute("""
    SELECT COUNT(*)
    FROM raw_transactions
    WHERE customer_id IS NULL
""").fetchone()[0]

# Check for duplicate transaction IDs
duplicate_ids = con.execute("""
    SELECT COUNT(*)
    FROM (
        SELECT transaction_id
        FROM raw_transactions
        WHERE transaction_id IS NOT NULL
        GROUP BY transaction_id
        HAVING COUNT(*) > 1
    )
""").fetchone()[0]

# Check for invalid transaction amounts
invalid_amounts = con.execute("""
    SELECT COUNT(*)
    FROM raw_transactions
    WHERE amount IS NULL OR amount <= 0
""").fetchone()[0]

# Check for invalid transaction statuses
invalid_statuses = con.execute("""
    SELECT COUNT(*)
    FROM raw_transactions
    WHERE transaction_status NOT IN (
        'Successful', 'Failed', 'Pending'
    )
    OR transaction_status IS NULL
""").fetchone()[0]

# Display the validation results
print("FINSTREAM NG - DATA QUALITY REPORT")
print("-----------------------------------")

print("Missing transaction IDs:", missing_ids)
print("Missing customer IDs:", missing_customers)
print("Duplicate transaction IDs:", duplicate_ids)
print("Invalid transaction amounts:", invalid_amounts)
print("Invalid transaction statuses:", invalid_statuses)

# Close database connection
con.close()
