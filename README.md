# Fault Line

Fault Line tests how fragile a SQL report is by deliberately damaging the data and checking whether the numbers change without any error.

Live demo: https://fault-line-vanshvi.streamlit.app/
## The problem

Imagine a company dashboard that shows revenue per customer. A data load accidentally runs twice, so some orders are duplicated. SQL does not complain. The dashboard simply shows one customer's revenue as 105,000 instead of 52,500, and nobody notices.

These are silent failures: the query runs, no error appears, and the numbers are wrong. Fault Line reproduces this kind of bug on purpose, measures how badly a report is affected, and adds checks that block the report when the data is bad.

## What I built

1. **A small shop database and two SQL reports.** Revenue by customer, and revenue by month, built with DuckDB.
2. **A chaos toolbox.** Functions that damage a copy of the data in three realistic ways: duplicated rows, missing values (NULLs), and shifted dates.
3. **Risk labels.** Each damage type is run 20 times with different random seeds, and every result is labeled LOW, MEDIUM or HIGH based on how much the report changed.
4. **Guards.** Three checks (duplicate keys, NULL values, monthly totals compared with a saved baseline) that block a report when the data looks wrong.
5. **A web app.** A Streamlit page where you can run the fragility report and see a before and after demo.

## Results

On a small synthetic shop dataset, the three guards flagged all 60 of 60 damaged runs (20 runs for each damage type) and stayed quiet on clean data.

| Damage type | What it does to the report | Example from my tests |
|---|---|---|
| Duplicated rows | Revenue goes up, no error | One customer's revenue jumped from 52,500 to 102,500 |
| NULL values | Revenue shrinks or disappears, no error | One customer's revenue dropped from 4,300 to NULL |
| Shifted dates | Revenue lands in the wrong month, total looks fine | January revenue fell from 54,500 to 4,500 while February rose from 53,000 to 103,000 |

Without a guard, every one of these changes happens silently. With the guards on, the report is blocked and the problem is named.
## How to run it

You need Python 3.9 or newer.

```
git clone https://github.com/vanshvijain/fault-line.git
cd fault-line
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python make_data.py
python make_baseline.py
python -m streamlit run app.py
```

The app opens in your browser at http://localhost:8501. To see the fragility report in the terminal instead, run `python fault_line.py`.

On Mac or Linux, activate the environment with `source venv/bin/activate` instead.

## Limitations

- **Small synthetic data.** The test database has 3 tables and 8 orders, so the results are a proof of concept, not proof that the guards work on any real database.
- **Hand-picked thresholds.** The risk labels (under 10 percent is LOW, under 40 is MEDIUM, otherwise HIGH) and the 20 percent monthly limit were chosen by me and would need tuning on real data.
- **Fixed reports.** Fault Line currently analyzes two built-in SQL reports. It cannot yet take any SQL file you give it.
- **Percent change can mislead.** A month with very small revenue can show a huge percent swing, so I cap the change at 100 percent for the date damage.
- **The monthly guard can be fooled.** If a date shift happens to swap two months with similar totals, the check can miss it. This happened in my own test, where January's revenue moved into February and the totals were nearly equal.

## What I would add next

- More damage types, such as unit changes and drifting values.
- Support for uploading any SQL file.
- An LLM that explains the risks in plain English.