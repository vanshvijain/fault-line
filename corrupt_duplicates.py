import shutil
import duckdb

shutil.copy("shop.duckdb", "shop_corrupt.duckdb")

con = duckdb.connect("shop_corrupt.duckdb")

before = con.sql("SELECT COUNT(*) FROM orders").fetchall()[0][0]
print("orders before:", before)

con.sql("""
INSERT INTO orders
SELECT * FROM orders WHERE order_id IN (1001, 1004)
""")

after = con.sql("SELECT COUNT(*) FROM orders").fetchall()[0][0]
print("orders after:", after)