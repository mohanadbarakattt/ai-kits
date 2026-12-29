---
name: enforce-database-rules
description: Use to write or check views, stored procedures and triggers in SQL Server (T-SQL), above all when batches mix good and bad rows, or when someone will test the code with edge cases.
---

# Enforce database rules

Read the brief twice and underline what will be tested. Then read the real creation script: exact table names, types, keys, identity columns and the values used in codes. Old briefs lie around, so check the year.

## Pick the smallest tool
| Rule | Use |
|---|---|
| One row, one table | `CHECK` |
| Link between tables | Foreign key |
| Compares rows or tables | Trigger |
| Changes data on request | Stored procedure |
| Answers a question | View |

If the brief asks for a trigger, use a trigger.

## A trigger sees the whole statement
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

## Procedures
- **Safe to run twice:** the second run changes nothing.
- Several changes that belong together go in one transaction, with `SET XACT_ABORT ON`, `TRY/CATCH`, `ROLLBACK` and `THROW`.
- Use a cursor only when each row depends on the one before, such as records broken in date order. Add a second sort column, because two events can share a date.
- Decide what happens on the first run, when the table is empty.
- Ranking with ties 1, 2, 2, 4 is `RANK()`, or 1 plus the number of better rows.

## Views
- Start from the list that must appear in full and `LEFT JOIN` the rest.
- Group by the ID, not the name. Two people can share a name.
- Count "times broken" as different values minus 1, and check the case with no values so it never shows −1.
- `STRING_AGG` needs SQL Server 2017. `STUFF(... FOR XML PATH(''))` works on older versions but turns `&` into `&amp;`, so turn it back.

## Try to break it
Run on a real SQL Server, on a copy, with your own test data. For each object:
- one good row, one bad row, both in one statement, no rows at all
- NULL in each column, an ID that does not exist, a duplicate key
- an update that changes the key of several rows, some good and some bad
- ties, equal dates, same names, names with `&` and `<`
- `INSERT ... SELECT`, `MERGE`, `IDENTITY_INSERT`
- empty tables, the procedure run twice, an error halfway
- the script itself run twice

Write the expected result **before** running. For counts and rankings, compare with a separate calculation on random data.

## Hand over
One script that runs from top to bottom, more than once, with short comments. Add a note of one or two sentences per object in words the author can say out loud, and the tests in another folder. Before sending, open the copy that will be sent and check it is the last version.
