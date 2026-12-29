# User stories

## US1: Apply once

As an **applicant**, I want to see what is missing before I submit, so that I don't get asked again later.

- Given I have left out a required item, when I press submit, then I see a list of what is missing and nothing is sent.
- Given everything is filled in, when I press submit, then I get a reference number.
- Given I leave part way through, when I come back within 14 days, then my answers are still there.

## US2: Choose how to share bank data

As an **applicant**, I want to choose between connecting my bank and uploading statements, so that I stay in control of my information.

- Given I am about to share bank data, when the page opens, then it tells me what is collected, from whom, why and who will see it.
- Given I don't want to connect my bank, when I choose upload, then I can still finish my application.
- Given the bank connection is down, when I try to connect, then I am offered the upload option.

## US3: Confirm income

As a **loan officer**, I want income matched to evidence, so that I don't rely on the applicant's word alone.

- Given the applicant states a salary, when bank data shows regular pay, then the system shows both figures side by side.
- Given income goes up and down, when the sum runs, then 80% of the average is counted.
- Given no income can be found, when the sum runs, then the file is flagged and is never shown as clear.

## US4: Use fair living costs

As a **loan officer**, I want stated costs compared with a benchmark, so that I can spot costs that look too low.

- Given food is stated as $500 and the benchmark is $650, when the sum runs, then $650 is used and the difference is shown.
- Given the applicant explains a lower cost, when I accept it, then I must record why before the lower figure is used.
- Given a credit card has a $3,000 limit, when the sum runs, then $150 a month is counted.
- Given the applicant sends regular support to family, when costs are sorted, then it is counted as a commitment.

## US5: See the result and the flags

As a **loan officer**, I want one summary with the surplus and any flags, so that I know where to spend my time.

- Given the surplus after the buffer is zero or more and no flags are open, when the sum runs, then the suggestion is "Clear".
- Given money is left before the buffer but not after it, when the sum runs, then the suggestion is "Ask more".
- Given the repayment is more than 30% of counted income, when the sum runs, then the file is flagged.
- Given income does not cover commitments and the repayment, when the sum runs, then the suggestion is "Not enough left".

## US6: Ask only what matters

As an **applicant**, I want questions about specific items only, so that I don't have to send everything again.

- Given two items are flagged, when the officer contacts me, then the message covers only those two items.
- Given I have replied, when the officer updates a figure, then the sum runs again and the old figure stays in the record.
- Given a flag is explained but the figure is right, when the officer closes it, then a note is required.

## US7: Get a decision I can understand

As an **applicant**, I want a decision from a person with clear reasons, so that I know where I stand.

- Given the system has made a suggestion, when no officer has decided, then no decision is sent.
- Given I am declined, when I get the message, then it gives the main reasons, how to correct wrong information and how to complain.
- Given I am approved, when I get the contract, then the required disclosure comes with it and I have it before I sign.

## US8: Show how the decision was made

As a **compliance manager**, I want one complete record for each application, so that I can show how we reached the decision.

- Given a decision is made, when it is saved, then the record holds the inquiries, evidence, figures, benchmark version, flags, notes and reasons.
- Given saving fails, when the officer submits the decision, then nothing is sent to the applicant and the officer sees an error.
- Given a borrower asks for the record, when I export it, then I get one readable file with no information about other people.
- Given a record is less than 7 years old, when someone tries to delete it, then the system stops them.

## US9: Check quality without checking everything

As a **team leader**, I want a random sample of finished files, so that I can find problems without reviewing every file.

- Given files were finished this week, when I ask for a sample, then approvals and declines are both included.
- Given I find a mistake, when I record it, then the file goes back to an officer and the change is kept in the record.
