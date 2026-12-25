---
name: group-customers
description: Use to split customers or other rows into groups with k-means, choose how many groups, name them, and show them in a Power BI dashboard. Works with SAS, SAS Viya Model Studio, Python or R.
---

# Group the customers

Needs a clean table with one row per customer. If there is none, make it first.

## 1. Start from a question
One model with every column gives groups nobody can name. Write one business question per grouping and pick 3 to 5 numeric columns that answer it.

| Question | Columns, for example |
|---|---|
| Who brings the money, and who is leaving? | number of orders, days since the last one, average price |
| How do they buy? | shares by class, weekend, days booked ahead |
| What extras can we sell? | share of orders with each extra, share by channel |

Never put two columns with a correlation of 0.8 or more, or -0.8 or less, in the same model. That idea would count twice.

## 2. Run it
1. Put every column on the same scale (mean 0, standard deviation 1). Otherwise the one with the biggest numbers decides.
2. Try 2 to 8 groups, save R-squared and draw the elbow.
3. Choose the number where the gain drops **and** where each group could get a different action.
4. Fix the seed and use several starts if the tool allows it.
5. Describe the groups in the original units: size, averages, share of money.

```sas
proc stdize data=abt out=std method=std; var n_orders recency_days avg_price; run;
proc fastclus data=std maxclusters=4 maxiter=100 out=clus; var n_orders recency_days avg_price; run;
```

## 3. Be honest about strength
- A clear elbow is a finding. No elbow means the groups only describe, so say that.
- Run it again in a second tool. Groups that stay are safe to act on. Borders always move a little.
- A tiny group can be real and still too small for a campaign.

## 4. Name them last
Look at the averages, then give a short plain name: "Frequent flyers", "Rare big spenders", "Inactive". Group numbers can change between runs, so check the names against the averages every time. Give each group one action.

## 5. Show it in Power BI
- Load two tables: the transactions, and one row per customer with the group name. Link them on the customer ID, one to many.
- Page 1 describes the business. Page 2 has a slicer for the group, and everything on the page answers to it.
- Write simple measures: revenue, orders, distinct customers, average, rate.
- Check that the totals match the clean data exactly.

**Two revenue numbers can both be right.** The groups are made on capped values, but money must come from the real transactions. In one project the top group had 48% of capped spend and 52% of real revenue. Report the real one and explain the difference.

## Traps in SAS Viya
- Model Studio may refuse a table promoted from SAS Studio, saying it has no data. Save a CSV and import that inside Model Studio.
- Run the Manage Variables node once before you open it.
- `filename filesrvc` with `fcopy` once copied an Excel file as 0 bytes with no error. Check the size of the copy.
- After changing the names, run everything again so tables, charts and screenshots agree.
