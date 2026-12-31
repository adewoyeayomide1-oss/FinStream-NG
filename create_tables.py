
import duckdb

con = duckdb.connect("finstream.duckdb")

# Create our raw transactions table
con.execute("""
    CREATE TABLE IF NOT EXISTS raw_transactions (
        transaction_id VARCHAR,
        customer_id VARCHAR,
        transaction_type VARCHAR,
        amount DECIMAL(18,2),
        currency VARCHAR,
        channel VARCHAR,
        transaction_status VARCHAR,
        transaction_timestamp TIMESTAMP,
        location VARCHAR,
        state VARCHAR,
        failure_reason VARCHAR,
        created_at TIMESTAMP
    )
""")

print("raw_transactions table created successfully!")

# Close the database connection
con.close()
