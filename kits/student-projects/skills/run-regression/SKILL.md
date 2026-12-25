---
name: run-regression
description: Use for econometrics or regression work in R, such as yes or no outcomes (LPM, logit, probit), time series with unit roots, panel data (fixed and random effects, Hausman), difference-in-differences and instrumental variables. Covers choosing the model, robust errors, tests and plain interpretation.
---

# Run a regression

Read the brief for the packages allowed, the questions and the format. Look at the data before any model: rows, blanks, units, a plot. Then ask what the coefficient should mean and what could fake it.

## Choose by the data
| Data | Start with | Errors |
|---|---|---|
| Outcome is 0 or 1 | LPM, then logit or probit | Robust (HC1) for the LPM |
| One thing over time | Unit root test, then OLS with trend and season | Newey-West if errors are linked over time |
| Many units over time | Pooled, random and fixed effects | Clustered by unit |
| A policy hits one group | Difference-in-differences | Clustered by unit |
| People choose the treatment | Instrumental variable | Robust or clustered, as above |

## Yes or no outcomes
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

## Time series
- Test each series with `ur.df(x, type = "trend", lags = 4)` from urca. Drop the last lag while it is not significant, then compare tau3 with its critical value.
- Both stationary around a trend: use levels **with the trend**. Leaving it out gives its growth to whatever else is growing. In one project the effect of ads went from 1.1 to 4.9.
- Unit roots: use differences, or test for cointegration.
- Monthly data needs month dummies.
- Durbin-Watson sees only the first lag. Add Breusch-Godfrey at 12 for monthly data. Newey-West corrects the errors, not the coefficients.
- Test a forecast on months the model has not seen, against "the same month last year".

## Panels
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

## Difference-in-differences
```r
library(sandwich); library(lmtest)
m <- lm(y ~ treated * post, data = d)
coeftest(m, vcov = vcovCL, cluster = ~id)
```
- First do it by hand with four averages. The regression without controls must give the same number.
- Parallel trends is the key assumption. Plot both groups, then run an event study: effects before the policy should be near zero. That supports the assumption and does not prove it.

## Instruments
```r
library(AER)
iv <- ivreg(y ~ x + w | z + w, data = d)
summary(iv, diagnostics = TRUE)
```
- The instrument must move x (first stage F well above 10) and touch y only through x. The second cannot be tested with one instrument, so argue it.
- Wu-Hausman rejects: OLS and IV differ, x is endogenous. Sargan needs more instruments than problem variables.
- The result is for people the instrument moved. To judge a whole offer, the difference-in-differences may be the right number. Say which question each one answers.

## Say it plainly
| Model | A coefficient b means |
|---|---|
| y on x | x up by 1, y up by b |
| log y on log x | x up by 1%, y up by about b% |
| log y on x | x up by 1, y up by (exp(b) − 1) × 100% |
| LPM, x is a share from 0 to 1 | x up by 0.01, chance up by b percentage points |

Give the size, the unit, "other things equal", the error and whether it makes sense. Significant does not mean large, and a high R-squared does not mean cause. More sales than ad spend is not yet profit.

## Hand over
One script that runs from an empty session, with sections named after the questions, and answers in a separate document. Run it from the start one last time and copy the numbers from that run.
