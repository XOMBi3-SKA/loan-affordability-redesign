# Loan Affordability Check Redesign

How could a small New Zealand lender check that a customer can afford a loan, without treating every application as a hard one?

I mapped a slow, manual affordability check, redesigned it around the current lending rules, and wrote the requirements and user stories a team would need to build it. I then coded the core calculation and ran it on a public loan dataset to see how the rules behave.

Built by **Shahriar Kabir Adib**, Master of Business Informatics at Yoobee, Auckland.

> **This is a portfolio case study.** Fernbrook Finance is a made up lender. The current process, the rates and the thresholds are my assumptions. Nothing here comes from a real lender, and none of it is legal advice.

## The redesigned process

![Redesigned process in BPMN: the system gathers and checks the figures, and the loan officer handles open flags and makes the decision](diagrams/redesigned_process.png)

The system gathers the figures and does the sums. The loan officer spends time on open flags and makes every decision.

## The current process

![Current process in BPMN: the loan officer collects, types and calculates everything, then a team leader reviews every file](diagrams/current_process.png)

## What changes

| Problem in the current process | Change | Why it helps |
|---|---|---|
| Applications arrive incomplete, so staff ask for statements again and again | The online form only accepts a complete application | Removes the first loop |
| Staff type every expense into a spreadsheet | The system sorts bank data and compares it with benchmarks | Staff check figures and stop typing them |
| Every file gets the same checks and a second review | Open flags decide how much more to ask | Harder cases get the time |
| A decline is a standard email | The customer gets the reasons and next steps | They know what would need to change |
| Notes sit in emails and spreadsheets | Inquiries, results and reasons are saved in one record | The lender can show how it decided |

## Trying the rules on sample data

I ran the calculation on 4,454 applications from a public credit scoring dataset on Kaggle.

![Results: 37.9% of applications were clear, 41.1% needed more questions and 21.1% did not have enough left. Bad credit marks were 8.9%, 37.6% and 44.3%](docs/img/sample_results.png)

| Suggested next step | Applications | Share | Marked as bad credit in the file |
|---|---|---|---|
| Clear, officer reviews the summary | 1,686 | 37.9% | 8.9% |
| Ask more, at least one open flag | 1,829 | 41.1% | 37.6% |
| Not enough left each month | 939 | 21.1% | 44.3% |

The rules sorted this sample in a sensible order. They also flagged 41.1% of it, which is a lot of work for loan officers, so the flags would need tuning before anyone used them. The order held when I changed the interest rate and the debt assumption.

**What this can't tell you:** the data is from overseas, not from New Zealand customers. I did not change any values to look like New Zealand figures. The file does not name its country or currency, and it says nothing about living cost benchmarks, so that step is not tested. A bad credit mark is not the same thing as substantial hardship.

## The documents

| Document | What is in it |
|---|---|
| [Process notes](docs/01_process.md) | Both processes step by step, with a worked example |
| [Requirements](docs/02_requirements.md) | 15 functional and 6 quality requirements, each with its source |
| [User stories](docs/03_user_stories.md) | 9 stories with acceptance criteria |
| [Rules and sources](docs/04_rules_and_sources.md) | The New Zealand rules I worked from, with official links |
| [Assumptions](docs/05_assumptions.md) | What I made up, what I left out and what I would measure |

The diagrams open in [draw.io](https://app.diagrams.net) from the `.drawio` files in [`diagrams/`](diagrams).

## Run it yourself

1. Install Python 3.11 or later, then run `pip install -r requirements.txt`.
2. Download `CreditScoring.csv` from [Kaggle](https://www.kaggle.com/datasets/nightcrawler101/creditscoring-csv) and put it in `data/raw/`.
3. Run the sample check and the tests from the main folder:

```bash
python src/run_sample.py
python -m pytest
```

## Data source

[CreditScoring.csv on Kaggle](https://www.kaggle.com/datasets/nightcrawler101/creditscoring-csv), uploaded by data-maverick and listed there as Apache 2.0. The same file, byte for byte, is in [Gaston Sanchez's credit scoring project](https://github.com/gastonstat/CreditScoring), which says it is based on Tomas Aluja's data mining course at the Universitat Politècnica de Catalunya in Barcelona. The Kaggle page does not name that source, so I link to the file and have not copied it here.

## Tools

BPMN in draw.io, Python (pandas, matplotlib), pytest
