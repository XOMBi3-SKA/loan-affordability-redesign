# The current and redesigned process

Fernbrook Finance is a made up lender. It offers personal loans from $2,000 to $30,000 at a fixed rate, with no security and no guarantor. The current process is my assumption of how a small lender might work.

## Current process

![Current process](../diagrams/current_process.png)

1. The applicant emails a form and the loan officer checks it.
2. The loan officer emails for 90 days of bank statements, and asks again until everything is there.
3. The loan officer types income and every expense into a spreadsheet, runs a credit check and works out what is left each month.
4. A team leader reviews every file. Files with mistakes go back to be typed again.
5. The applicant gets a contract or a standard decline email.

**Where it goes wrong:** two loops of rework, the same effort for easy and hard cases, and records spread over emails and spreadsheets.

## Redesigned process

![Redesigned process](../diagrams/redesigned_process.png)

1. The online form collects the loan purpose, income, expenses, debts and permission to collect data. It only accepts a complete application.
2. The system gets the credit report and reads the bank data, either through a connection the applicant agrees to or from uploaded statements.
3. The system sorts income and spending, and compares stated living costs with a benchmark.
4. The system works out the monthly surplus after a buffer and raises flags.
5. If any flag is open, the loan officer asks about those items only. The officer updates the figures, or closes the flag with a note, and the sum runs again.
6. The loan officer reviews the summary, decides and gives reasons.
7. The system saves the record before anything goes to the applicant.
8. The applicant gets the disclosure and contract, or a decline with reasons and next steps.

An applicant can withdraw at any point. I left that and system outages off the diagram to keep it readable.

## How the calculation works

Counted income, less living costs, debt payments, the new repayment and a buffer. All figures are monthly.

| Suggested next step | When it applies |
|---|---|
| Clear | There is money left after the buffer and no open flags |
| Ask more | There is money left before the buffer, but at least one flag is open |
| Not enough left | Income does not cover the commitments and the new repayment |

These are suggestions for the loan officer. The system never approves or declines anyone.

## Worked example

A made up applicant asks for $10,000 over 36 months at 14.95% a year.

| Line | Amount | Note |
|---|---|---|
| Salary after tax | $4,800 | Confirmed from bank data |
| Overtime, $300 on average | $240 | 80% counted because it goes up and down |
| **Counted income** | **$5,040** | |
| Rent, applicant's share | $1,900 | |
| Food | $650 | Applicant said $500, benchmark is $650, so the higher figure is used |
| Transport, power, phone and insurance | $740 | |
| Family support overseas | $200 | Regular, so it counts |
| Car loan | $380 | From the credit report |
| Credit card with a $3,000 limit | $150 | 5% of the limit, not the current balance |
| **Commitments** | **$4,020** | |
| New repayment | $346.41 | |
| Buffer, 10% of commitments | $402.00 | |
| **Surplus after the buffer** | **$271.59** | Suggested next step: Clear |

The benchmark and every other figure in this example are made up. The same example runs as a test in [`tests/test_affordability.py`](../tests/test_affordability.py).
