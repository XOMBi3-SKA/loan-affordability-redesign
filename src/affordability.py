"""Monthly affordability check for the made up lender Fernbrook Finance.

The rules match docs/02_requirements.md. Every rate below is an assumption
for this case study, not a figure from a real lender or from the law.
"""
from dataclasses import dataclass, field

UNEVEN_INCOME_COUNTED = 0.80   # share of irregular income that is counted
BUFFER_RATE = 0.10             # buffer as a share of monthly commitments
LARGE_REPAYMENT_SHARE = 0.30   # repayment above this share of income is flagged

CLEAR = "Clear"
ASK = "Ask more"
SHORT = "Not enough left"


@dataclass
class Result:
    counted_income: float
    commitments: float
    repayment: float
    buffer: float
    surplus: float
    outcome: str
    flags: list = field(default_factory=list)


def monthly_repayment(amount, months, annual_rate):
    """Fixed monthly repayment on a loan paid off evenly over its term."""
    if months <= 0:
        raise ValueError("The term must be at least one month")
    r = annual_rate / 12
    if r == 0:
        return amount / months
    return amount * r / (1 - (1 + r) ** -months)


def assess(steady_income, uneven_income, expenses, debt_payments, repayment,
           flags=()):
    """Work out what is left each month and suggest the next step.

    The suggestion goes to a loan officer. It is never a decision.
    """
    flags = list(flags)
    counted = steady_income + uneven_income * UNEVEN_INCOME_COUNTED
    commitments = expenses + debt_payments
    buffer = commitments * BUFFER_RATE
    before_buffer = counted - commitments - repayment
    surplus = before_buffer - buffer

    if before_buffer < 0:
        outcome = SHORT
    else:
        if surplus < 0:
            flags.append("Surplus is inside the buffer")
        if counted > 0 and repayment / counted > LARGE_REPAYMENT_SHARE:
            flags.append("Repayment is large for the income")
        outcome = ASK if flags else CLEAR
    return Result(counted, commitments, repayment, buffer, surplus, outcome, flags)
