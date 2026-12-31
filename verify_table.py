
import duckdb

# Connect to our existing database
con = duckdb.connect("finstream.duckdb")

# Ask DuckDB to describe the table
result = con.execute("""
    DESCRIBE raw_transactions
""").fetchdf()

# Display the table structure
print(result)

# Close the connection
con.close()
