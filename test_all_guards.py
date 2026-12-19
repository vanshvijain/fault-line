from chaos import make_copy, inject_duplicates, inject_nulls, shift_dates
from guards import run_all_guards

print("clean:", run_all_guards("shop.duckdb"))

make_copy("shop.duckdb", "shop_corrupt.duckdb")
inject_duplicates("shop_corrupt.duckdb", "orders", 100)
print("duplicates:", run_all_guards("shop_corrupt.duckdb"))

make_copy("shop.duckdb", "shop_corrupt.duckdb")
inject_nulls("shop_corrupt.duckdb", "orders", "quantity", 100)
print("nulls:", run_all_guards("shop_corrupt.duckdb"))

make_copy("shop.duckdb", "shop_corrupt.duckdb")
shift_dates("shop_corrupt.duckdb", "orders", 30, 100)
print("dates:", run_all_guards("shop_corrupt.duckdb"))