import duckdb
from chaos import make_copy, shift_dates
from measure import percent_change, risk_label

sql = open("report_monthly.sql").read()
clean = duckdb.connect("shop.duckdb").sql(sql).fetchall()
clean_by_month = {str(row[0])[:7]: row[1] for row in clean}

total = {month: 0.0 for month in clean_by_month}
runs = 20

for seed in range(1, runs + 1):
    make_copy("shop.duckdb", "shop_corrupt.duckdb")
    shift_dates("shop_corrupt.duckdb", "orders", 30, 40, seed)
    dirty = duckdb.connect("shop_corrupt.duckdb").sql(sql).fetchall()
    dirty_by_month = {str(row[0])[:7]: row[1] for row in dirty}
    for month in clean_by_month:
        change = percent_change(clean_by_month[month], dirty_by_month.get(month))
        total[month] += min(abs(change), 100)

print("Shifted dates (30 days, 40 percent), over", runs, "runs")
for month in total:
    avg = total[month] / runs
    print(month, "-> average size of change:", round(avg, 1), "|", risk_label(avg))