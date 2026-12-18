import duckdb
from chaos import make_copy, inject_duplicates, inject_nulls, shift_dates
from measure import percent_change, risk_label


def duplicates_labels(runs=20):
    sql = open("report.sql").read()
    clean = duckdb.connect("shop.duckdb").sql(sql).fetchall()
    clean_by_name = {row[0]: row[2] for row in clean}

    total = {name: 0.0 for name in clean_by_name}

    for seed in range(1, runs + 1):
        make_copy("shop.duckdb", "shop_corrupt.duckdb")
        inject_duplicates("shop_corrupt.duckdb", "orders", 30, seed)
        dirty = duckdb.connect("shop_corrupt.duckdb").sql(sql).fetchall()
        dirty_by_name = {row[0]: row[2] for row in dirty}
        for name in clean_by_name:
            change = percent_change(clean_by_name[name], dirty_by_name.get(name))
            total[name] += change

    return {name: risk_label(total[name] / runs) for name in total}
def nulls_labels(runs=20):
    sql = open("report.sql").read()
    clean = duckdb.connect("shop.duckdb").sql(sql).fetchall()
    clean_by_name = {row[0]: row[2] for row in clean}

    total = {name: 0.0 for name in clean_by_name}

    for seed in range(1, runs + 1):
        make_copy("shop.duckdb", "shop_corrupt.duckdb")
        inject_nulls("shop_corrupt.duckdb", "orders", "quantity", 30, seed)
        dirty = duckdb.connect("shop_corrupt.duckdb").sql(sql).fetchall()
        dirty_by_name = {row[0]: row[2] for row in dirty}
        for name in clean_by_name:
            change = percent_change(clean_by_name[name], dirty_by_name.get(name))
            total[name] += change

    return {name: risk_label(total[name] / runs) for name in total} 
def dates_labels(runs=20):
    sql = open("report_monthly.sql").read()
    clean = duckdb.connect("shop.duckdb").sql(sql).fetchall()
    clean_by_month = {str(row[0])[:7]: row[1] for row in clean}

    total = {month: 0.0 for month in clean_by_month}

    for seed in range(1, runs + 1):
        make_copy("shop.duckdb", "shop_corrupt.duckdb")
        shift_dates("shop_corrupt.duckdb", "orders", 30, 40, seed)
        dirty = duckdb.connect("shop_corrupt.duckdb").sql(sql).fetchall()
        dirty_by_month = {str(row[0])[:7]: row[1] for row in dirty}
        for month in clean_by_month:
            change = percent_change(clean_by_month[month], dirty_by_month.get(month))
            total[month] += min(abs(change), 100)

    return {month: risk_label(total[month] / runs) for month in total}