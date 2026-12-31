
import duckdb

con = duckdb.connect("finstream.duckdb")

# Inspect the staging table structure
schema = con.execute("""
    DESCRIBE stg_transactions
""").fetchdf()

print("\nSTAGING TABLE STRUCTURE")
print("=" * 40)
print(schema.to_string(index=False))

# Inspect a few transaction records
sample = con.execute("""
    SELECT *
    FROM stg_transactions
    LIMIT 3
""").fetchdf()

print("\nSAMPLE TRANSACTIONS")
print("=" * 40)
print(sample.to_string(index=False))

con.close()
