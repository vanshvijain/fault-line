import duckdb
from chaos import make_copy, inject_duplicates


def duplicate_keys(db_path, table, key):
    con = duckdb.connect(db_path)
    rows = con.sql(
        f"SELECT {key}, COUNT(*) FROM {table} GROUP BY {key} HAVING COUNT(*) > 1"
    ).fetchall()
    con.close()
    return len(rows)
def null_count(db_path, table, column):
    con = duckdb.connect(db_path)
    count = con.sql(
        f"SELECT COUNT(*) FROM {table} WHERE {column} IS NULL"
    ).fetchall()[0][0]
    con.close()
    return count

if __name__ == "__main__":
    make_copy("shop.duckdb", "shop_corrupt.duckdb")
    inject_duplicates("shop_corrupt.duckdb", "orders", 100)

    print("clean orders:", duplicate_keys("shop.duckdb", "orders", "order_id"))
    print("damaged orders:", duplicate_keys("shop_corrupt.duckdb", "orders", "order_id"))
    print("damaged customers:", duplicate_keys("shop_corrupt.duckdb", "customers", "customer_id"))
    