
import duckdb

# Connect to our DuckDB database
con = duckdb.connect("finstream.duckdb")

# Execute an SQL query
result = con.execute("""
    SELECT
        'FinStream NG' AS project_name,
        1000 AS sample_transactions,
        'SUCCESS' AS pipeline_status
""").fetchdf()

# Display the result
print(result)

# Close the database connection
con.close()
