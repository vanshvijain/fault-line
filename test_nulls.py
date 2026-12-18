import duckdb
from chaos import make_copy, inject_nulls

make_copy("shop.duckdb", "shop_corrupt.duckdb")
inject_nulls("shop_corrupt.duckdb", "orders", "quantity", 30)

con = duckdb.connect("shop_corrupt.duckdb")
nulls = con.sql("SELECT COUNT(*) FROM orders WHERE quantity IS NULL").fetchall()[0][0]
print("quantity values turned into NULL:", nulls)
con.close()

sql = open("report.sql").read()
con = duckdb.connect("shop_corrupt.duckdb")
print(con.sql(sql))
con.close()