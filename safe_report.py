import duckdb
from chaos import make_copy, inject_nulls
from guards import duplicate_keys, null_count


def safe_report(db_path):
    bad = duplicate_keys(db_path, "orders", "order_id")
    if bad > 0:
        return "BLOCKED: " + str(bad) + " duplicate order_id values found"
    missing = null_count(db_path, "orders", "quantity")
    if missing > 0:
        return "BLOCKED: " + str(missing) + " NULL quantity values found"
    sql = open("report.sql").read()
    return duckdb.connect(db_path).sql(sql)


if __name__ == "__main__":
    make_copy("shop.duckdb", "shop_corrupt.duckdb")
    inject_nulls("shop_corrupt.duckdb", "orders", "quantity", 100)

    print("CLEAN DATA:")
    print(safe_report("shop.duckdb"))
    print()
    print("DAMAGED DATA:")
    print(safe_report("shop_corrupt.duckdb"))