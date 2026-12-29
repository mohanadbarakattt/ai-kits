---
name: clean-data
description: Use to clean a messy dataset, or to turn a table of transactions into one row per customer (an analytic base table), in SAS, SAS Viya, Python, R or Excel. Covers duplicates, impossible values, gaps, outliers, new variables and correlations.
---

# Clean the data

**Read the brief and the data dictionary first.** Write down what one row is now, what one row must be at the end, and the date the data stops.

## Order
1. **Import and look.** Rows, columns, types, blanks, minimum, maximum and every spelling of every category. Keep the raw file untouched.
2. **Duplicates.** Compare total rows with distinct record IDs. Remove by ID, not by eye.
3. **Coherence.** Flag each broken rule in its own column and count it before fixing anything: a price of 0 or less, age 187, booked after departure, start equal to end, a member with no points.
4. **Fix.** An impossible value becomes missing, so the rest of the row survives. Delete a row only when it cannot be repaired, and write how many went and why.
5. **Fill the gaps,** from the closest fact to the weakest guess (table below).
6. **New variables** on the transaction rows: lead time, total spend, 0/1 flags.
7. **One row per customer:** counts, recency from a fixed date, sums, averages, and the share of rows with each flag.
8. **Outliers,** on the customer table. Cap at Q1 − 1.5 × IQR and Q3 + 1.5 × IQR. Leave shares between 0 and 1 alone.
9. **Check:** no missing values, sensible ranges, row counts that add up at every step.
10. **Correlations.** List every pair at 0.8 or more, or -0.8 or less. Keep the columns if the brief asks for them, and say which ones not to use together.

Do coherence before outliers. A wrong value is an error to fix, an extreme one may be your best customer.

## Fill gaps with a reason
| Gap | Fill with |
|---|---|
| A fact shared by a group, such as the distance of one flight | The value on the other rows of that group, then the median of the same route |
| A price | The median of the same class and type |
| Something fixed about a person, such as age | Their value on other rows, then the overall median |
| A blank category | Find out what blank means first |

Blank can be an answer. In one project 40% of loyalty tiers were blank. An automatic tool filled them with "Basic", the most common tier. Those people had 0 points: they were not members.

Use the median when a few large values pull the mean.

## In SAS
```sas
proc sort data=raw out=nodup nodupkey dupout=dups; by record_id; run;

proc sort data=step3; by route; run;
proc stdize data=step3 out=step4 reponly method=median;
  by route;
  var distance duration;
run;

proc sql;
  create table abt as
  select customer_id,
         count(*)                     as n_orders,
         '30SEP2026'd - max(order_dt) as recency_days,
         sum(spend)                   as total_spend,
         mean(web_flag)               as pct_web
  from clean group by customer_id;
quit;
```
- `reponly` fills the gaps and leaves the other values alone. Without it, `proc stdize` rescales the whole column.
- Sort by the same variables before every `by`.
- One file per step, run in order, output saved after each. It makes errors and screenshots easy to place.
- SAS Studio writes code. Model Studio is a drag and drop pipeline that needs a target, even for work with none, and may split the data into parts. Use it to explore or to check, and look at what each imputation did.

## Prove it
Do the same steps a second time in another tool, such as pandas, and compare row counts, sums and a few customers. This catches wrong joins and wrong order that a clean log hides.

## Hand over
The customer table, the strong correlations, the code, and a table with one line per step: problem, how many rows, what you did, why. Say what share of values you filled, and what the data cannot tell.
