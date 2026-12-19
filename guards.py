import json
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


def months_off_baseline(db_path, limit_percent=20):
    baseline = json.load(open("baseline.json"))
    sql = open("report_monthly.sql").read()
    con = duckdb.connect(db_path)
    rows = con.sql(sql).fetchall()
    con.close()
    current = {str(row[0])[:7]: float(row[1] or 0) for row in rows}

    off = 0
    for month in set(baseline) | set(current):
        expected = baseline.get(month, 0.0)
        actual = current.get(month, 0.0)
        if expected == 0:
            change = 100.0 if actual != 0 else 0.0
        else:
            change = abs(actual - expected) / expected * 100
        if change > limit_percent:
            off += 1
    return off


def run_all_guards(db_path):
    problems = []

    dupes = duplicate_keys(db_path, "orders", "order_id")
    if dupes > 0:
        problems.append(str(dupes) + " duplicate order_id values")

    nulls = null_count(db_path, "orders", "quantity")
    if nulls > 0:
        problems.append(str(nulls) + " NULL quantity values")

    months = months_off_baseline(db_path)
    if months > 0:
        problems.append(str(months) + " months off baseline")

    return problems


if __name__ == "__main__":
    make_copy("shop.duckdb", "shop_corrupt.duckdb")
    inject_duplicates("shop_corrupt.duckdb", "orders", 100)

    print("clean orders:", duplicate_keys("shop.duckdb", "orders", "order_id"))
    print("damaged orders:", duplicate_keys("shop_corrupt.duckdb", "orders", "order_id"))
    print("damaged customers:", duplicate_keys("shop_corrupt.duckdb", "customers", "customer_id"))