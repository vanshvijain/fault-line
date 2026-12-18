import duckdb
from chaos import make_copy, inject_duplicates
from measure import percent_change

sql = open("report.sql").read()

make_copy("shop.duckdb", "shop_corrupt.duckdb")
inject_duplicates("shop_corrupt.duckdb", "orders", 30)

clean = duckdb.connect("shop.duckdb").sql(sql).fetchall()
dirty = duckdb.connect("shop_corrupt.duckdb").sql(sql).fetchall()

clean_by_name = {row[0]: row[2] for row in clean}
dirty_by_name = {row[0]: row[2] for row in dirty}

print("DAMAGE TYPE: duplicates")
for name in clean_by_name:
    change = percent_change(clean_by_name[name], dirty_by_name.get(name))
    print(name, "->", round(change, 1), "percent")