import duckdb

print(duckdb.sql("SELECT 42 AS answer, 'hello fault line' AS message"))