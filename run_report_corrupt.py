import duckdb

con = duckdb.connect("shop_corrupt.duckdb")
sql = open("report.sql").read()

print(con.sql(sql))