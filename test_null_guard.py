from chaos import make_copy, inject_nulls
from guards import null_count

make_copy("shop.duckdb", "shop_corrupt.duckdb")
inject_nulls("shop_corrupt.duckdb", "orders", "quantity", 100)

print("clean NULLs:", null_count("shop.duckdb", "orders", "quantity"))
print("damaged NULLs:", null_count("shop_corrupt.duckdb", "orders", "quantity"))