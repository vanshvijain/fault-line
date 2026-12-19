import duckdb


def build_database(path="shop.duckdb"):
    con = duckdb.connect(path)

    con.sql("""
    CREATE OR REPLACE TABLE customers AS
    SELECT * FROM (VALUES
        (1, 'Asha', 'Hyderabad'),
        (2, 'Ravi', 'Mumbai'),
        (3, 'Meera', 'Delhi'),
        (4, 'Kiran', 'Hyderabad')
    ) AS t(customer_id, name, city)
    """)

    con.sql("""
    CREATE OR REPLACE TABLE products AS
    SELECT * FROM (VALUES
        (101, 'Laptop', 'Electronics', 50000.00),
        (102, 'Headphones', 'Electronics', 2000.00),
        (103, 'Notebook', 'Stationery', 100.00)
    ) AS t(product_id, product_name, category, price)
    """)

    con.sql("""
    CREATE OR REPLACE TABLE orders AS
    SELECT * FROM (VALUES
        (1001, 1, 101, 1, DATE '2026-01-05'),
        (1002, 1, 103, 5, DATE '2026-01-06'),
        (1003, 2, 102, 2, DATE '2026-01-10'),
        (1004, 3, 101, 1, DATE '2026-02-01'),
        (1005, 3, 103, 10, DATE '2026-02-03'),
        (1006, 4, 102, 1, DATE '2026-02-14'),
        (1007, 2, 103, 3, DATE '2026-03-02'),
        (1008, 1, 102, 1, DATE '2026-03-15')
    ) AS t(order_id, customer_id, product_id, quantity, order_date)
    """)

    con.close()


if __name__ == "__main__":
    build_database()
    print("shop.duckdb created")