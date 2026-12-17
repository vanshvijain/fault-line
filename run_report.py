import duckdb

con = duckdb.connect("shop.duckdb")
sql = open("report.sql").read()

print(con.sql(sql))