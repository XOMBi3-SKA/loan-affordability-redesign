# Assumptions, limits and measures

## What I made up

- Fernbrook Finance, its products, staff roles and current process. I did not interview a real lender.
- Every rate and threshold: 80% of uneven income, 5% of a card limit, a 10% buffer and the 30% repayment flag. None of these come from the law or the Code. A real lender would set them from its own data and get them checked.
- The figures in the worked example.

## What I assumed about the sample data

- The file does not state its country, currency or units. I read income and expenses as monthly amounts in the same unit as the loan. An [earlier project that uses the file](https://github.com/gastonstat/CreditScoring) treats them the same way.
- The file has no interest rate, so I used 12% a year. I also ran 8% and 18%.
- The file gives total debt but no debt payments. I used 1% of the debt a month, the share used in that earlier project, and also ran 3%.
- An income of zero or 99999999 is treated as missing. That covers 381 applications, and all of them go to "Ask more".
- One row had no credit result, so I left it out.
- The expenses column is one total, so the food, card and benchmark rules could not be tried.

| Settings | Clear | Ask more | Not enough left |
|---|---|---|---|
| 12% interest, 1% of debt (used in the README) | 1,686, 8.9% bad | 1,829, 37.6% bad | 939, 44.3% bad |
| 8% interest, 1% of debt | 1,770, 9.4% bad | 1,792, 38.5% bad | 892, 44.6% bad |
| 18% interest, 1% of debt | 1,540, 8.3% bad | 1,893, 35.9% bad | 1,021, 43.7% bad |
| 12% interest, 3% of debt | 1,609, 8.8% bad | 1,745, 37.4% bad | 1,100, 41.7% bad |

"Bad" means marked as bad credit in the file. I did not tune the rules to improve these results.

## Risks to watch

| Risk | How the design handles it |
|---|---|
| Benchmarks are too high for people who live cheaply | An officer can accept a lower figure with a reason |
| The system sorts a payment into the wrong group | The officer and the applicant can correct it, and the old figure is kept |
| Officers agree with every suggestion without thinking | Reasons are required, and team leaders check a random sample |
| Flags such as uneven income slow down some groups of people more than others | Check flag and decline rates by employment type, and change the rules if the gap can't be justified |
| People without online banking are left out | Upload is always available |

## What I would measure

I have no results from a live process, so there are no savings to claim. A pilot would record these for the current process first, then compare:

- Time from application to decision
- Number of times an applicant is asked for more information
- Share of applications with an open flag
- Share of sampled files with a complete record
- Missed payments in the first 6 months, by suggested next step
- Complaints about affordability decisions
