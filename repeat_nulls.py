import duckdb
from chaos import make_copy, inject_nulls
from measure import percent_change, risk_label

sql = open("report.sql").read()
clean = duckdb.connect("shop.duckdb").sql(sql).fetchall()
clean_by_name = {row[0]: row[2] for row in clean}

worst = {name: 0.0 for name in clean_by_name}
total = {name: 0.0 for name in clean_by_name}
runs = 20

for seed in range(1, runs + 1):
    make_copy("shop.duckdb", "shop_corrupt.duckdb")
    inject_nulls("shop_corrupt.duckdb", "orders", "quantity", 30, seed)
    dirty = duckdb.connect("shop_corrupt.duckdb").sql(sql).fetchall()
    dirty_by_name = {row[0]: row[2] for row in dirty}
    for name in clean_by_name:
        change = percent_change(clean_by_name[name], dirty_by_name.get(name))
        total[name] += change
        if change < worst[name]:
            worst[name] = change

print("NULLs in quantity, 30 percent, over", runs, "runs")
for name in worst:
    avg = total[name] / runs
    print(name, "-> worst:", round(worst[name], 1), "| average:", round(avg, 1), "|", risk_label(avg))