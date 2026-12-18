import duckdb

con = duckdb.connect("shop.duckdb")
sql = open("report_monthly.sql").read()

print(con.sql(sql))