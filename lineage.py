import sqlglot
from sqlglot import exp

sql = open("report.sql").read()
tree = sqlglot.parse_one(sql)

for table in tree.find_all(exp.Table):
    print(table.name, "(alias:", table.alias + ")")
print()
for join in tree.find_all(exp.Join):
    print("JOIN", join.this.name, "ON", join.args["on"].sql()) 
print()
for agg in tree.find_all(exp.Sum):
    print("SUM of", agg.this.sql())

for group in tree.find_all(exp.Group):
    cols = [e.sql() for e in group.expressions]
    print("GROUP BY", cols)       