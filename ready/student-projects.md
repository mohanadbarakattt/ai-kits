# Student projects kit

Helps you do a data or business project yourself, understand it and hand it in: from messy data to a report you can defend.

You have been given this kit to work from. Pick the section that fits the request and follow it. If you cannot start helpers, take each role yourself, one after another.

---

# Skill: clean-data

*Use to clean a messy dataset, or to turn a table of transactions into one row per customer (an analytic base table), in SAS, SAS Viya, Python, R or Excel. Covers duplicates, impossible values, gaps, outliers, new variables and correlations.*

## Clean the data

**Read the brief and the data dictionary first.** Write down what one row is now, what one row must be at the end, and the date the data stops.

### Order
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

### Fill gaps with a reason
| Gap | Fill with |
|---|---|
| A fact shared by a group, such as the distance of one flight | The value on the other rows of that group, then the median of the same route |
| A price | The median of the same class and type |
| Something fixed about a person, such as age | Their value on other rows, then the overall median |
| A blank category | Find out what blank means first |

Blank can be an answer. In one project 40% of loyalty tiers were blank. An automatic tool filled them with "Basic", the most common tier. Those people had 0 points: they were not members.

Use the median when a few large values pull the mean.

### In SAS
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

### Prove it
Do the same steps a second time in another tool, such as pandas, and compare row counts, sums and a few customers. This catches wrong joins and wrong order that a clean log hides.

### Hand over
The customer table, the strong correlations, the code, and a table with one line per step: problem, how many rows, what you did, why. Say what share of values you filled, and what the data cannot tell.

---

# Skill: enforce-database-rules

*Use to write or check views, stored procedures and triggers in SQL Server (T-SQL), above all when batches mix good and bad rows, or when someone will test the code with edge cases.*

## Enforce database rules

Read the brief twice and underline what will be tested. Then read the real creation script: exact table names, types, keys, identity columns and the values used in codes. Old briefs lie around, so check the year.

### Pick the smallest tool
| Rule | Use |
|---|---|
| One row, one table | `CHECK` |
| Link between tables | Foreign key |
| Compares rows or tables | Trigger |
| Changes data on request | Stored procedure |
| Answers a question | View |

If the brief asks for a trigger, use a trigger.

### A trigger sees the whole statement
It fires once per statement, with every row in `inserted` and `deleted`. Never read one value into a variable.

When good rows must be saved and bad ones skipped, use `INSTEAD OF`. A `ROLLBACK` throws the good rows away.

```sql
CREATE TRIGGER TR_LOAN_INSERT ON LOAN INSTEAD OF INSERT
AS
BEGIN
    SET NOCOUNT ON;

    INSERT INTO LOAN (MEMBERID, BOOKID, LOANDATE)
    SELECT i.MEMBERID, i.BOOKID, i.LOANDATE
    FROM inserted i
    JOIN MEMBER m ON m.MEMBERID = i.MEMBERID
    JOIN BOOK b ON b.BOOKID = i.BOOKID
    WHERE m.AGE >= b.MINAGE;

    IF @@ROWCOUNT < (SELECT COUNT(*) FROM inserted)
        PRINT 'Some loans were not inserted: check the member, the book and the minimum age.';
END;
```

- Write the rule for `INSERT` **and** `UPDATE`.
- List every column. A column you forget in `INSTEAD OF UPDATE` is silently not updated.
- **Identity columns:** if someone may use `IDENTITY_INSERT ON`, keep their ID. Without it, the identity column in `inserted` is 0.
- **NULL:** `A <> B` is not true when one is NULL, so the row is skipped. Say so in the message.
- **Updates that change the key:** `inserted` and `deleted` no longer match on it. Join on a column that never changes. If there is none, let a key change through only when the update has one row, and refuse a bigger one with a clear message. Do not pair the rows by `ROW_NUMBER()`: SQL Server does not promise the same order in both tables, so a new row can be checked against the wrong old one.
- Do not create `#temp` tables in a trigger. The caller may have one with the same name. Use a table variable.
- **IDs that do not exist:** the join drops those rows, so the message must cover them too. In a table you did not join, SQL Server gives its own foreign key error and cancels the statement, as it does for a duplicate key.

### Procedures
- **Safe to run twice:** the second run changes nothing.
- Several changes that belong together go in one transaction, with `SET XACT_ABORT ON`, `TRY/CATCH`, `ROLLBACK` and `THROW`.
- Use a cursor only when each row depends on the one before, such as records broken in date order. Add a second sort column, because two events can share a date.
- Decide what happens on the first run, when the table is empty.
- Ranking with ties 1, 2, 2, 4 is `RANK()`, or 1 plus the number of better rows.

### Views
- Start from the list that must appear in full and `LEFT JOIN` the rest.
- Group by the ID, not the name. Two people can share a name.
- Count "times broken" as different values minus 1, and check the case with no values so it never shows −1.
- `STRING_AGG` needs SQL Server 2017. `STUFF(... FOR XML PATH(''))` works on older versions but turns `&` into `&amp;`, so turn it back.

### Try to break it
Run on a real SQL Server, on a copy, with your own test data. For each object:
- one good row, one bad row, both in one statement, no rows at all
- NULL in each column, an ID that does not exist, a duplicate key
- an update that changes the key of several rows, some good and some bad
- ties, equal dates, same names, names with `&` and `<`
- `INSERT ... SELECT`, `MERGE`, `IDENTITY_INSERT`
- empty tables, the procedure run twice, an error halfway
- the script itself run twice

Write the expected result **before** running. For counts and rankings, compare with a separate calculation on random data.

### Hand over
One script that runs from top to bottom, more than once, with short comments. Add a note of one or two sentences per object in words the author can say out loud, and the tests in another folder. Before sending, open the copy that will be sent and check it is the last version.

---

# Skill: finish-report

*Use to plan, write, check or submit a university report, its slides and its files, alone or in a group. Covers the brief, the school's template, plain writing, figures, speaker notes and the last check before the deadline.*

## Finish the report

### 1. Turn the brief into a checklist
One line per thing asked for, with the marks, the format and where it will appear. Note what you hand in, the file names, the page limit and the deadline with its time zone. If the brief and the class say different dates, plan for the earlier one and ask. Check that the brief is this year's.

Ask what help is allowed. If the work is individual, or AI must be declared, follow that.

### 2. Build it so it can be rebuilt
- Do the analysis first and freeze the numbers. Then write.
- Keep one source for each number. If one changes, change it everywhere: text, table, chart, slide and notes.
- Keep a folder per stage (data, code, results, report, slides), the final files at the top and old versions in one folder.
- Put the school's style on at the end: cover, logo, fonts, margins, page numbers. Styles, not hand formatting.

### 3. Write like the author
- Each step: what we did, why, what came out, what it means.
- Short sentences and words the person would say. If they cannot explain a sentence, cut it.
- Include real problems and what you did about them.
- Use the simplest method that answers the question. Every extra technique is one more thing to defend.
- Every figure and table has a number, a caption and a sentence that uses it.
- Put limits and assumptions in the open. Cite what you took from others.
- Mark missing facts as `[FILL: ...]`. Never invent one.

### 4. Slides
Titles say the finding: "The pharmacist is the bottleneck", not "Results". One message, one picture and few words per slide. Detail goes in the speaker notes with the speaker's name. Give each person slides that belong together, and practise with a clock.

Prepare the likely questions: why this method, where does this number come from, what would you change.

### 5. Last check
- Turn it into a PDF and look at every page: split tables, tiny charts, empty pages, contents with wrong page numbers.
- Search for `[FILL`, `TODO`, "Error! Reference" and test data.
- Check every number against the results once more.
- Names and student numbers: ask each person, use one spelling everywhere, and list only people who agreed to be there.
- Go back to the checklist from step 1, line by line.
- Open the files in the folder that will be sent. An old copy there is a common way to lose marks.
- The person submits, early, and keeps the receipt.

---

# Skill: group-customers

*Use to split customers or other rows into groups with k-means, choose how many groups, name them, and show them in a Power BI dashboard. Works with SAS, SAS Viya Model Studio, Python or R.*

## Group the customers

Needs a clean table with one row per customer. If there is none, make it first.

### 1. Start from a question
One model with every column gives groups nobody can name. Write one business question per grouping and pick 3 to 5 numeric columns that answer it.

| Question | Columns, for example |
|---|---|
| Who brings the money, and who is leaving? | number of orders, days since the last one, average price |
| How do they buy? | shares by class, weekend, days booked ahead |
| What extras can we sell? | share of orders with each extra, share by channel |

Never put two columns with a correlation of 0.8 or more, or -0.8 or less, in the same model. That idea would count twice.

### 2. Run it
1. Put every column on the same scale (mean 0, standard deviation 1). Otherwise the one with the biggest numbers decides.
2. Try 2 to 8 groups, save R-squared and draw the elbow.
3. Choose the number where the gain drops **and** where each group could get a different action.
4. Fix the seed and use several starts if the tool allows it.
5. Describe the groups in the original units: size, averages, share of money.

```sas
proc stdize data=abt out=std method=std; var n_orders recency_days avg_price; run;
proc fastclus data=std maxclusters=4 maxiter=100 out=clus; var n_orders recency_days avg_price; run;
```

### 3. Be honest about strength
- A clear elbow is a finding. No elbow means the groups only describe, so say that.
- Run it again in a second tool. Groups that stay are safe to act on. Borders always move a little.
- A tiny group can be real and still too small for a campaign.

### 4. Name them last
Look at the averages, then give a short plain name: "Frequent flyers", "Rare big spenders", "Inactive". Group numbers can change between runs, so check the names against the averages every time. Give each group one action.

### 5. Show it in Power BI
- Load two tables: the transactions, and one row per customer with the group name. Link them on the customer ID, one to many.
- Page 1 describes the business. Page 2 has a slicer for the group, and everything on the page answers to it.
- Write simple measures: revenue, orders, distinct customers, average, rate.
- Check that the totals match the clean data exactly.

**Two revenue numbers can both be right.** The groups are made on capped values, but money must come from the real transactions. In one project the top group had 48% of capped spend and 52% of real revenue. Report the real one and explain the difference.

### Traps in SAS Viya
- Model Studio may refuse a table promoted from SAS Studio, saying it has no data. Save a CSV and import that inside Model Studio.
- Run the Manage Variables node once before you open it.
- `filename filesrvc` with `fcopy` once copied an Excel file as 0 bytes with no error. Check the size of the copy.
- After changing the names, run everything again so tables, charts and screenshots agree.

---

# Skill: improve-process

*Use to map, analyse, simulate or redesign a business process (BPM), with BPMN models, Bizagi, AS-IS and TO-BE, what-if scenarios, bottlenecks, ROI and breakeven.*

## Improve a process

### 1. Read the case into a table
One line per step: who does it, how long, what can happen next and how often. Mark each number **given** or **assumed**. The assumptions are what you will be asked to defend.

Say why it is a process: a trigger, linked activities, several people, a result with value, repeated often.

### 2. Model today (AS-IS)
- One pool, one lane per role, and a lane for the system.
- Tasks are verb and object: "Check stock". Every gateway asks a question and every exit has a label.
- Draw the errors, not only the good path. Give each way of leaving its own end event, because the simulation then counts how many people leave and why.
- The chances leaving a gateway add up to 100%.
- If the drawing is too wide to read, print it in parts as well.

### 3. Analyse without numbers, then with them
**By hand:** value-adding, needed by the business, or waste, weighted by staff time. Then a list of issues with their effect, and "why" asked until you reach something you can change.

**Simulation inputs.** Follow the words of the case:

| The case says | Use |
|---|---|
| 220 customers in 8 hours, arriving on their own | Exponential, mean 480 ÷ 220 = 2.18 minutes |
| "About 1.5 minutes" | Triangular around 1.5 |
| "Between 0.75 and 1" | Uniform |
| "Usually 5, but it varies" | Normal, with a spread you justify |
| "Very flexible" | Exponential |
| A short standard action | Fixed |

In Bizagi, run the levels in order: process validation, time analysis, resource analysis, calendar analysis. The first two assume endless staff, so queues and use of staff only mean something from the third.

**Check before you trust it:** cases in equal cases out, each branch gets its share, and average times are near the case. One simulated day is one roll of the dice, so run many (30 is a good start) or say that you did not.

### 4. Ask what if
Change **one** thing per scenario: more demand, one person fewer in each role, a rush hour. The role whose loss hurts most is the bottleneck. Low average use can hide a terrible peak, so always test the rush.

### 5. Redesign (TO-BE)
- Link every change to an issue. Name the method (automate, less contact, specialise, move work) and what gets worse in time, cost, quality or flexibility.
- Include people and rules, not only software.
- List ideas you rejected and why.
- Simulate the new model with the **same arrivals**, once with today's staff and once with the new staff. That separates the redesign from the staff cut.
- New chances, such as "98% right after scanning", are your estimates. Say so.

### 6. Count the money
- One-off cost per change, plus 10% for surprises. Then the monthly running cost.
- Monthly gain = staff time that is really freed + a careful share of recovered sales × margin, not the full price.
- Salary cost includes employer tax and extra months where the law has them.
- Breakeven in months = one-off cost ÷ net monthly gain. ROI = (net gain over the period − one-off cost) ÷ one-off cost.
- Show it again with no staff change and with no recovered sales. If it fails there, the reader must know.

### Bizagi traps
- Save under a new name before every import, and keep the version that ran.
- After importing BPMN, check that roles are defined and attached to tasks. If Bizagi says resources are undefined, or staff use is 0%, they are not.
- Use one tool for every number in the report. Mixed engines give numbers that do not match.
- Export each scenario to Excel when it finishes, and name the file after the scenario.

### Hand over
Both models, the inputs with their reasons, the results side by side, the money, the limits and a small first step to try in one place.

---

# Skill: practise-sap

*Use to work through SAP S/4HANA exercises in Fiori with the Global Bike training company, understand what each step does, fix common errors and prepare a report with screenshots. Covers sales, purchasing, finance, controlling, HR and production.*

## Practise SAP

The person works in **their own** account and takes their own screenshots. You guide, explain and check. Do not put a name on someone else's solved file or swap its login pictures. Many of these exercises are individual, and document numbers and user names show who did the work.

### Before each exercise
1. Read the sheet to the end. Write down the user number (###), the company code, plant, sales or purchasing organisation, and the numbers the next step will need.
2. Say in one sentence what the business is doing and which document this step makes.
3. Search the app by its name in the launchpad. Names change a little between versions.

### The chains
**Sales, order to cash:** business partner → inquiry → quotation → sales order → stock check → outbound delivery, picking and goods issue → billing → customer payment → document flow.

**Purchasing, procure to pay:** supplier → product → stock check → purchase requisition → request for quotation → supplier quotations → compare and award → purchase order → goods receipt → supplier invoice → outgoing payment → supplier balance.

| Area | Apps to look for |
|---|---|
| Master data | Manage Business Partner, Manage Product Master Data |
| Sales | Manage Sales Orders, Track Sales Orders, Create Outbound Deliveries, Create Billing Documents, Post Customer Payment |
| Purchasing | Process Purchase Requisitions, Manage RFQs, Compare Supplier Quotations, Post Goods Receipt for Purchasing Document, Create Supplier Invoice, Post Outgoing Payments |
| Finance | Manage G/L Account Master Data, Manage Journal Entries, Balance Sheet/Income Statement |
| Controlling | Manage Cost Centers, cost center groups, cost element groups |
| Production | Maintain Bill of Material, Display Routing, Display Work Center, Stock/Requirements List |
| People | Organization and Staffing: unit, job, position, then hire, move, leave |

### Ideas to understand, not only click
- Goods issue and goods receipt change stock and post to finance. An order or a quotation does not.
- A journal entry has a type. DZ is a customer payment.
- Primary costs come from outside and reach the profit and loss. Secondary costs only move inside controlling.
- Each company code has its own currency.
- A bill of material says what goes in. A routing says how, where and how long.
- A job is general, a position is one seat, and a person fills the position from a date.

### When it goes wrong
| You see | Check |
|---|---|
| Nothing in the list | Press Go, clear old filters, use `*` with your number, such as `*###` |
| Many records with the same name | Pick yours by number, creator and date, not by name |
| "Mandatory condition PR00 is missing" | The product has no price for that sales area. Often the wrong product or number was picked |
| Red field or a red number at the bottom | Open the message. A required field is empty, sometimes on another tab |
| Cannot order or deliver | Sales area, plant and storage location on the product and partner, and the stock |
| Cannot edit a quotation | It may already be completed. Copy the request and make new quotations |
| A different result from the sheet | Dates, user number, and whether the step was saved or only a draft |

Write down every document number when it appears. Do not repeat a posting because the screen was slow. Look for the document first.

### Report
- Follow the name and file type the teacher asked for, week by week, since they may differ.
- One heading per exercise. Show the filled form before saving, and the message with the number after.
- Keep the user and date visible when the teacher wants proof of the account, and hide personal tabs.
- Answer the questions in your own words. If a step had to be redone, say so with the new number.
- Check at the end that the numbers in the text match the pictures.

---

# Skill: run-regression

*Use for econometrics or regression work in R, such as yes or no outcomes (LPM, logit, probit), time series with unit roots, panel data (fixed and random effects, Hausman), difference-in-differences and instrumental variables. Covers choosing the model, robust errors, tests and plain interpretation.*

## Run a regression

Read the brief for the packages allowed, the questions and the format. Look at the data before any model: rows, blanks, units, a plot. Then ask what the coefficient should mean and what could fake it.

### Choose by the data
| Data | Start with | Errors |
|---|---|---|
| Outcome is 0 or 1 | LPM, then logit or probit | Robust (HC1) for the LPM |
| One thing over time | Unit root test, then OLS with trend and season | Newey-West if errors are linked over time |
| Many units over time | Pooled, random and fixed effects | Clustered by unit |
| A policy hits one group | Difference-in-differences | Clustered by unit |
| People choose the treatment | Instrumental variable | Robust or clustered, as above |

### Yes or no outcomes
```r
logit <- glm(y ~ x1 + x2, data = d, family = binomial)
p <- function(data) predict(logit, data, type = "response")
mean(p(transform(d, x1 = x1 + 0.01)) - p(d)) / 0.01          # x1 is a number: effect of one unit
mean(p(transform(d, x2 = 1)) - p(transform(d, x2 = 0)))      # x2 is 0 or 1: effect of going from 0 to 1
```
- A logit coefficient is not a change in probability. Report the average effect, as above. If one unit is a big step for x1, such as 1.00 for a rate, report a smaller step and say which.
- The LPM reads easily but can predict below 0 or above 1. Count how often.
- Logit coefficients are about 1.6 to 1.8 times the probit ones. The predictions are nearly equal.
- Compare accuracy with the lazy guess that everyone is in the bigger group, and say which mistakes cost more.

### Time series
- Test each series with `ur.df(x, type = "trend", lags = 4)` from urca. Drop the last lag while it is not significant, then compare tau3 with its critical value.
- Both stationary around a trend: use levels **with the trend**. Leaving it out gives its growth to whatever else is growing. In one project the effect of ads went from 1.1 to 4.9.
- Unit roots: use differences, or test for cointegration.
- Monthly data needs month dummies.
- Durbin-Watson sees only the first lag. Add Breusch-Godfrey at 12 for monthly data. Newey-West corrects the errors, not the coefficients.
- Test a forecast on months the model has not seen, against "the same month last year".

### Panels
```r
library(plm)
p  <- pdata.frame(d, index = c("unit", "year"))
f  <- y ~ x1 + x2
fe <- plm(f, p, model = "within")
re <- plm(f, p, model = "random")
phtest(fe, re)
lmtest::coeftest(fe, vcov = vcovHC(fe, method = "arellano"))
```
- Big markets get more ads and sell more anyway. Pooled OLS mixes the two. Fixed effects compare each unit with itself.
- Hausman rejects: use fixed effects. If errors are linked, run the robust version too (`method = "aux"` with a `vcov`).
- Try year effects (`effect = "twoways"`) and test them with `pFtest`. In one project they cut the effect almost in half.

### Difference-in-differences
```r
library(sandwich); library(lmtest)
m <- lm(y ~ treated * post, data = d)
coeftest(m, vcov = vcovCL, cluster = ~id)
```
- First do it by hand with four averages. The regression without controls must give the same number.
- Parallel trends is the key assumption. Plot both groups, then run an event study: effects before the policy should be near zero. That supports the assumption and does not prove it.

### Instruments
```r
library(AER)
iv <- ivreg(y ~ x + w | z + w, data = d)
summary(iv, diagnostics = TRUE)
```
- The instrument must move x (first stage F well above 10) and touch y only through x. The second cannot be tested with one instrument, so argue it.
- Wu-Hausman rejects: OLS and IV differ, x is endogenous. Sargan needs more instruments than problem variables.
- The result is for people the instrument moved. To judge a whole offer, the difference-in-differences may be the right number. Say which question each one answers.

### Say it plainly
| Model | A coefficient b means |
|---|---|
| y on x | x up by 1, y up by b |
| log y on log x | x up by 1%, y up by about b% |
| log y on x | x up by 1, y up by (exp(b) − 1) × 100% |
| LPM, x is a share from 0 to 1 | x up by 0.01, chance up by b percentage points |

Give the size, the unit, "other things equal", the error and whether it makes sense. Significant does not mean large, and a high R-squared does not mean cause. More sales than ad spend is not yet profit.

### Hand over
One script that runs from an empty session, with sections named after the questions, and answers in a separate document. Run it from the start one last time and copy the numbers from that run.

---

# Skill: run-survey

*Use to plan a market research survey, write the questionnaire, build it in Google Forms, clean the answers, analyse them and reach a go or no-go decision.*

## Run a survey

### 1. Decide what the answer will change
Write the decision, one main goal, up to six smaller goals and the question that serves each. A question that serves none comes out.

**Set the rule before any answer arrives.** For example: go if 40% or more would use it weekly, **and** the best feature scores 4.0 or more out of 5, **and** half accept the effort. Some met means revise. None met means stop.

A survey shows what goes together. It cannot show what causes what, or measure the effect of a product that does not exist yet.

### 2. Choose the people
- Say who counts and how you check it. Use the words people use for themselves: in one survey the first seven people were screened out because they did not recognise the name of their own school in the question.
- Do not screen out the people you need to compare with. If tool use is what you study, keep those who use none.
- WhatsApp, Moodle and Instagram are ways to reach people, not a list of the population. With no list, the sample is not random and the results describe only the people who answered.
- Aim well above the minimum, since cleaning removes some.

### 3. Write the questions
- Order: consent, screening, easy habits, opinions, sensitive topics, the idea, price, profile.
- One idea per question. Time and frequency are exact: "in the past month", not "often".
- Ask for real numbers if you will calculate with them. Ranges cannot be turned back into numbers.
- Use a tested scale as it is, and do not reword it. Note its scoring and which items are reversed.
- Explain a new idea with an example, then ask one question that shows whether they understood.
- People rate everything as important. Add a top-three ranking.
- Include one attention check, outside the scale so it is never averaged in.
- Ask no names or emails unless you need them. Say who you are, how long it takes and what happens to the data.

### 4. Build and pilot
Google Forms cannot end a survey by the number of boxes ticked, and has no true ranking. Filter the first in cleaning, and use a grid limited to one answer per column for the second. For a long form, an Apps Script makes the questions match the plan exactly.

Try it with five people who say what they think as they answer. Time them, test every jump, fix it, then **delete the test answers** before the launch.

### 5. Collect real answers
Check every evening: how many, from whom, how many pass.

**Never fill in answers, and never analyse rows you cannot vouch for.** Answers seconds apart, or the same pattern again and again, are a sign. Remove them and write it down. If there are too few, send reminders, widen the group, ask for more time, or report the small number. A made-up result is worthless and can cost the whole course.

### 6. Clean and analyse
- Keep a raw sheet, a clean sheet, an analysis sheet and a log of every removed row with its reason. Use formulas, so new answers update the results.
- Start with counts, percentages and averages. Report the number of answers with each.
- Check a scale with Cronbach's alpha before averaging it. A high alpha does not make unrelated questions one idea.
- Test only the links you wrote down before. Report the ones that failed, and the ones you could not test because everyone gave the same answer.
- Read the size, not only the p-value. A correlation of 0.21 is about 4% shared variation.

### 7. Report
Hold the results against the rule and say go, revise or stop. Then the next steps, and a slide or section on what the data cannot say. If you widened the group or changed a question halfway, say when and why.
