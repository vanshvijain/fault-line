from chaos import make_copy, shift_dates
from guards import months_off_baseline

make_copy("shop.duckdb", "shop_corrupt.duckdb")
shift_dates("shop_corrupt.duckdb", "orders", 30, 100)

print("clean months off:", months_off_baseline("shop.duckdb"))
print("damaged months off:", months_off_baseline("shop_corrupt.duckdb"))