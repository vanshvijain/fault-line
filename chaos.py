import shutil
import duckdb


def make_copy(source, target):
    shutil.copy(source, target)


def inject_duplicates(db_path, table, percent, seed=42):
    con = duckdb.connect(db_path)
    con.sql(f"""
    INSERT INTO {table}
    SELECT * FROM {table}
    USING SAMPLE {percent} PERCENT (bernoulli, {seed})
    """)
    con.close()
    
def inject_nulls(db_path, table, column, percent, seed=7):
    con = duckdb.connect(db_path)
    con.sql(f"""
    UPDATE {table}
    SET {column} = NULL
    WHERE order_id IN (
        SELECT order_id FROM {table}
        USING SAMPLE {percent} PERCENT (bernoulli, {seed})
    )
    """)
    con.close()
    
def shift_dates(db_path, table, days, percent, seed=11):
    con = duckdb.connect(db_path)
    con.sql(f"""
    UPDATE {table}
    SET order_date = order_date + INTERVAL {days} DAY
    WHERE order_id IN (
        SELECT order_id FROM {table}
        USING SAMPLE {percent} PERCENT (bernoulli, {seed})
    )
    """)
    con.close()