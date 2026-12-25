---
name: practise-sap
description: Use to work through SAP S/4HANA exercises in Fiori with the Global Bike training company, understand what each step does, fix common errors and prepare a report with screenshots. Covers sales, purchasing, finance, controlling, HR and production.
---

# Practise SAP

The person works in **their own** account and takes their own screenshots. You guide, explain and check. Do not put a name on someone else's solved file or swap its login pictures. Many of these exercises are individual, and document numbers and user names show who did the work.

## Before each exercise
1. Read the sheet to the end. Write down the user number (###), the company code, plant, sales or purchasing organisation, and the numbers the next step will need.
2. Say in one sentence what the business is doing and which document this step makes.
3. Search the app by its name in the launchpad. Names change a little between versions.

## The chains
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

## Ideas to understand, not only click
- Goods issue and goods receipt change stock and post to finance. An order or a quotation does not.
- A journal entry has a type. DZ is a customer payment.
- Primary costs come from outside and reach the profit and loss. Secondary costs only move inside controlling.
- Each company code has its own currency.
- A bill of material says what goes in. A routing says how, where and how long.
- A job is general, a position is one seat, and a person fills the position from a date.

## When it goes wrong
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

## Report
- Follow the name and file type the teacher asked for, week by week, since they may differ.
- One heading per exercise. Show the filled form before saving, and the message with the number after.
- Keep the user and date visible when the teacher wants proof of the account, and hide personal tabs.
- Answer the questions in your own words. If a step had to be redone, say so with the new number.
- Check at the end that the numbers in the text match the pictures.
