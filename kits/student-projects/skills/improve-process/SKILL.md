---
name: improve-process
description: Use to map, analyse, simulate or redesign a business process (BPM), with BPMN models, Bizagi, AS-IS and TO-BE, what-if scenarios, bottlenecks, ROI and breakeven.
---

# Improve a process

## 1. Read the case into a table
One line per step: who does it, how long, what can happen next and how often. Mark each number **given** or **assumed**. The assumptions are what you will be asked to defend.

Say why it is a process: a trigger, linked activities, several people, a result with value, repeated often.

## 2. Model today (AS-IS)
- One pool, one lane per role, and a lane for the system.
- Tasks are verb and object: "Check stock". Every gateway asks a question and every exit has a label.
- Draw the errors, not only the good path. Give each way of leaving its own end event, because the simulation then counts how many people leave and why.
- The chances leaving a gateway add up to 100%.
- If the drawing is too wide to read, print it in parts as well.

## 3. Analyse without numbers, then with them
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

## 4. Ask what if
Change **one** thing per scenario: more demand, one person fewer in each role, a rush hour. The role whose loss hurts most is the bottleneck. Low average use can hide a terrible peak, so always test the rush.

## 5. Redesign (TO-BE)
- Link every change to an issue. Name the method (automate, less contact, specialise, move work) and what gets worse in time, cost, quality or flexibility.
- Include people and rules, not only software.
- List ideas you rejected and why.
- Simulate the new model with the **same arrivals**, once with today's staff and once with the new staff. That separates the redesign from the staff cut.
- New chances, such as "98% right after scanning", are your estimates. Say so.

## 6. Count the money
- One-off cost per change, plus 10% for surprises. Then the monthly running cost.
- Monthly gain = staff time that is really freed + a careful share of recovered sales × margin, not the full price.
- Salary cost includes employer tax and extra months where the law has them.
- Breakeven in months = one-off cost ÷ net monthly gain. ROI = (net gain over the period − one-off cost) ÷ one-off cost.
- Show it again with no staff change and with no recovered sales. If it fails there, the reader must know.

## Bizagi traps
- Save under a new name before every import, and keep the version that ran.
- After importing BPMN, check that roles are defined and attached to tasks. If Bizagi says resources are undefined, or staff use is 0%, they are not.
- Use one tool for every number in the report. Mixed engines give numbers that do not match.
- Export each scenario to Excel when it finishes, and name the file after the scenario.

## Hand over
Both models, the inputs with their reasons, the results side by side, the money, the limits and a small first step to try in one place.
