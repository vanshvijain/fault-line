import sqlglot
from sqlglot import exp

sql = open("report.sql").read()
tree = sqlglot.parse_one(sql)

for join in tree.find_all(exp.Join):
    table = join.this.name
    on = join.args["on"]
    key = [c for c in on.find_all(exp.Column) if c.table == join.this.alias][0].name
    print("JOIN on", table, "using key", key)
    print("  Suggested guard:")
    print(f"  SELECT {key}, COUNT(*) FROM {table} GROUP BY {key} HAVING COUNT(*) > 1")
    print("  (this should return zero rows)")
    print()