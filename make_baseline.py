import json
import duckdb

sql = open("report_monthly.sql").read()
rows = duckdb.connect("shop.duckdb").sql(sql).fetchall()

baseline = {str(row[0])[:7]: float(row[1]) for row in rows}

with open("baseline.json", "w") as f:
    json.dump(baseline, f, indent=2)

print(baseline)