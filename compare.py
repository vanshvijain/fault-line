import duckdb

sql = open("report.sql").read()

clean = duckdb.connect("shop.duckdb").sql(sql).fetchall()
dirty = duckdb.connect("shop_corrupt.duckdb").sql(sql).fetchall()

clean_by_name = {row[0]: row[2] for row in clean}
dirty_by_name = {row[0]: row[2] for row in dirty}

print("name | clean | corrupted | difference")
for name in clean_by_name:
    c = clean_by_name[name]
    d = dirty_by_name[name]
    print(name, "|", c, "|", d, "|", d - c)