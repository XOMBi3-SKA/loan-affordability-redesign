# Requirements

Priority: **Must** for the first release, **Should** if time allows, **Could** for later.

The source column shows whether a requirement comes from the law, from the Responsible Lending Code or from my own design choice. See [rules and sources](04_rules_and_sources.md).

## Functional requirements

| ID | Requirement | Priority | Source | Story |
|---|---|---|---|---|
| FR1 | The form must record what the loan is for, the amount and the term the applicant wants | Must | Act, section 9C(3)(a) | US1 |
| FR2 | The form must list missing items and only accept a complete application | Must | Design choice | US1 |
| FR3 | The applicant must be able to connect bank data or upload statements | Must | Design choice | US2 |
| FR4 | The system must tell the applicant what will be collected, from whom and why, before collecting it | Must | Privacy Act, principles 3 and 3A | US2 |
| FR5 | Income must be confirmed from reliable evidence, not only from what the applicant says | Must | Code, chapter 5 | US3 |
| FR6 | Income that goes up and down must be counted at a reduced rate, set at 80% | Must | Code, chapter 5. The rate is mine | US3 |
| FR7 | Stated living costs must be compared with a current benchmark, and the higher figure used unless an officer records why not | Must | Code, 5.19.d. The higher figure rule is mine | US4 |
| FR8 | Credit cards must be assessed on the limit, set at 5% of the limit a month | Must | Code, chapter 5. The rate is mine | US4 |
| FR9 | The system must work out the monthly surplus after a buffer, set at 10% of commitments | Must | Code, 5.7. The rate is mine | US5 |
| FR10 | The system must flag missing data, uneven income, repayment problems, a repayment above 30% of income, and a surplus inside the buffer | Must | Code, 5.26. The thresholds are mine | US5 |
| FR11 | The loan officer must be able to ask about flagged items only, and must update the figure or close the flag with a note | Must | Design choice | US6 |
| FR12 | A loan officer must make every approval and decline, and record the reasons | Must | Design choice | US7 |
| FR13 | The system must save the inquiries, figures, benchmark version, flags, notes, result and reasons before the applicant is told | Must | Act, section 9CA | US8 |
| FR14 | An approved applicant must get the required disclosure before entering the contract. A declined applicant must get the reasons and next steps | Must | Act, section 17 for disclosure. Decline reasons are my design choice | US7 |
| FR15 | A team leader should be able to pick a random sample of finished files to check | Should | Design choice | US9 |

## Quality requirements

| ID | Requirement | Priority | Source |
|---|---|---|---|
| QR1 | Inquiry records must be kept for at least 7 years after the inquiry | Must | Act, section 9CA(9) |
| QR2 | A requested record must be ready to send free of charge within 20 working days | Must | Act, section 9CA(5) to (7) |
| QR3 | Rates, thresholds and benchmarks must be changed in one place, with the date and the person recorded | Must | Design choice |
| QR4 | Only staff working on an application, and staff checking quality, can see its bank data | Must | Privacy Act, principle 5 |
| QR5 | Pages for applicants must meet WCAG 2.2 level AA and use plain language | Should | Design choice |
| QR6 | If the bank connection is down, the applicant must still be able to upload statements | Must | Design choice |

## Out of scope for the first release

Joint applications, guarantors, secured loans, credit cards, high cost loans, loan increases and automatic approvals. Several of these have extra rules of their own.
