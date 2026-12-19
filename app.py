import streamlit as st
from analyze import duplicates_labels, nulls_labels, dates_labels

st.title("Fault Line")
st.write("Find where your SQL breaks silently when data goes wrong.")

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