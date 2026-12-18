import duckdb
from chaos import make_copy, shift_dates

make_copy("shop.duckdb", "shop_corrupt.duckdb")
shift_dates("shop_corrupt.duckdb", "orders", 30, 40)

sql = open("report_monthly.sql").read()
con = duckdb.connect("shop_corrupt.duckdb")
print(con.sql(sql))
con.close()
