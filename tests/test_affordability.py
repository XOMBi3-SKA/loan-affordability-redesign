"""Checks that match the acceptance criteria in docs/03_user_stories.md."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from affordability import ASK, CLEAR, SHORT, assess, monthly_repayment


def test_worked_example():
    repayment = monthly_repayment(10000, 36, 0.1495)
    r = assess(4800, 300, 3490, 530, repayment)
    assert round(repayment, 2) == 346.41
    assert r.counted_income == 5040
    assert r.commitments == 4020
    assert round(r.buffer, 2) == 402
    assert round(r.surplus, 2) == 271.59
    assert r.outcome == CLEAR


def test_surplus_inside_buffer_is_flagged_not_declined():
    r = assess(4400, 0, 3500, 500, 300)
    assert r.outcome == ASK
    assert r.flags == ["Surplus is inside the buffer"]


def test_shortfall_is_reported():
    assert assess(4000, 0, 3500, 500, 300).outcome == SHORT


def test_uneven_income_is_discounted():
    assert assess(0, 1000, 0, 0, 0).counted_income == 800


def test_open_flag_stops_a_clear_result():
    assert assess(6000, 0, 2000, 0, 300, ["Income is missing"]).outcome == ASK


def test_large_repayment_is_flagged():
    r = assess(3000, 0, 1000, 0, 1000)
    assert r.flags == ["Repayment is large for the income"]


def test_zero_interest_and_bad_term():
    assert monthly_repayment(1200, 12, 0) == 100
    with pytest.raises(ValueError):
        monthly_repayment(1200, 0, 0.1)
