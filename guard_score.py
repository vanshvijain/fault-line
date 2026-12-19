from chaos import make_copy, inject_duplicates, inject_nulls, shift_dates
from guards import run_all_guards

runs = 20
caught = {"duplicates": 0, "nulls": 0, "dates": 0}

for seed in range(1, runs + 1):
    make_copy("shop.duckdb", "shop_corrupt.duckdb")
    inject_duplicates("shop_corrupt.duckdb", "orders", 30, seed)
    if run_all_guards("shop_corrupt.duckdb"):
        caught["duplicates"] += 1

    make_copy("shop.duckdb", "shop_corrupt.duckdb")
    inject_nulls("shop_corrupt.duckdb", "orders", "quantity", 30, seed)
    if run_all_guards("shop_corrupt.duckdb"):
        caught["nulls"] += 1

    make_copy("shop.duckdb", "shop_corrupt.duckdb")
    shift_dates("shop_corrupt.duckdb", "orders", 30, 40, seed)
    if run_all_guards("shop_corrupt.duckdb"):
        caught["dates"] += 1

print("Guards caught, out of", runs, "damaged runs each:")
for kind in caught:
    print(kind, "->", caught[kind], "of", runs)