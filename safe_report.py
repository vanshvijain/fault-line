import duckdb
from chaos import make_copy, inject_duplicates
from guards import duplicate_keys


def safe_report(db_path):
    bad = duplicate_keys(db_path, "orders", "order_id")
    if bad > 0:
        return "BLOCKED: " + str(bad) + " duplicate order_id values found"
    sql = open("report.sql").read()
    return duckdb.connect(db_path).sql(sql)


make_copy("shop.duckdb", "shop_corrupt.duckdb")
inject_duplicates("shop_corrupt.duckdb", "orders", 100)

print("CLEAN DATA:")
print(safe_report("shop.duckdb"))
print()
print("DAMAGED DATA:")
print(safe_report("shop_corrupt.duckdb"))