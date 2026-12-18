import duckdb
from chaos import make_copy, inject_duplicates

make_copy("shop.duckdb", "shop_corrupt.duckdb")

con = duckdb.connect("shop_corrupt.duckdb")
before = con.sql("SELECT COUNT(*) FROM orders").fetchall()[0][0]
con.close()
print("orders before:", before)

inject_duplicates("shop_corrupt.duckdb", "orders", 30)

con = duckdb.connect("shop_corrupt.duckdb")
after = con.sql("SELECT COUNT(*) FROM orders").fetchall()[0][0]
con.close()
print("orders after:", after)