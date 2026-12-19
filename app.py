import os
from make_data import build_database

if not os.path.exists("shop.duckdb"):
    build_database()
import streamlit as st
import duckdb
from analyze import duplicates_labels, nulls_labels, dates_labels
from chaos import make_copy, inject_duplicates
from guards import run_all_guards

st.title("Fault Line")
st.write("Find where your SQL breaks silently when data goes wrong.")

st.header("1. Fragility report")
if st.button("Run fragility report"):
    with st.spinner("Damaging the data 60 times. This takes a few seconds..."):
        dup = duplicates_labels()
        nul = nulls_labels()
        dat = dates_labels()

    st.subheader("Revenue by customer (report.sql)")
    st.write("Damage: duplicates")
    st.table(dup)
    st.write("Damage: NULLs")
    st.table(nul)

    st.subheader("Revenue by month (report_monthly.sql)")
    st.write("Damage: shifted dates")
    st.table(dat)

st.header("2. Before and after demo")
if st.button("Run demo"):
    sql = open("report.sql").read()

    make_copy("shop.duckdb", "shop_corrupt.duckdb")
    inject_duplicates("shop_corrupt.duckdb", "orders", 100)

    clean_rows = duckdb.connect("shop.duckdb").sql(sql).fetchall()
    dirty_rows = duckdb.connect("shop_corrupt.duckdb").sql(sql).fetchall()

    st.subheader("Clean data")
    st.table({"customer": [r[0] for r in clean_rows], "revenue": [float(r[2]) for r in clean_rows]})

    st.subheader("Damaged data, no guard (silently wrong)")
    st.table({"customer": [r[0] for r in dirty_rows], "revenue": [float(r[2]) for r in dirty_rows]})

    st.subheader("Damaged data, guards on")
    problems = run_all_guards("shop_corrupt.duckdb")
    if problems:
        st.error("BLOCKED: " + "; ".join(problems))
    else:
        st.success("No problems found")