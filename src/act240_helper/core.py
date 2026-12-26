"""Core ACT240 / SOA Exam FM formulas, amortization tables, and practice generator."""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class InterestConversions:
    """Equivalent annual interest / discount / force-of-interest rates."""

    effective_i: float
    effective_d: float
    discount_v: float
    force_delta: float
    nominal_i_m: float
    nominal_d_m: float
    compounding_m: int


@dataclass(frozen=True)
class AmortizationRow:
    """Single period in a loan amortization schedule."""

    period: int
    payment: float
    interest_paid: float
    principal_repaid: float
    ending_balance: float


def convert_interest(effective_i: float, m: int = 12) -> InterestConversions:
    """Convert effective annual rate i into d, v, delta, i^(m), and d^(m)."""
    if effective_i <= -1.0 or m <= 0:
        raise ValueError("Require effective_i > -1 and m > 0.")
    v = 1.0 / (1.0 + effective_i)
    d = effective_i * v
    delta = math.log(1.0 + effective_i)
    i_m = m * ((1.0 + effective_i) ** (1.0 / m) - 1.0)
    d_m = m * (1.0 - (1.0 - d) ** (1.0 / m))
    return InterestConversions(effective_i, d, v, delta, i_m, d_m, m)


def annuity_immediate_pv(n: int, i: float) -> float:
    """Present value a_{n|i} of $1 paid at end of each period for n periods."""
    if abs(i) < 1e-12:
        return float(n)
    return (1.0 - (1.0 + i) ** (-n)) / i


def annuity_due_pv(n: int, i: float) -> float:
    """Present value a_ddot_{n|i} of $1 paid at start of each period."""
    return (1.0 + i) * annuity_immediate_pv(n, i)


def annuity_immediate_fv(n: int, i: float) -> float:
    """Accumulated value s_{n|i} at time n."""
    return annuity_immediate_pv(n, i) * ((1.0 + i) ** n)


def increasing_annuity_immediate_pv(n: int, i: float) -> float:
    """Arithmetic increasing annuity (Ia)_{n|i} paying 1, 2, ..., n."""
    if abs(i) < 1e-12:
        return n * (n + 1) / 2.0
    v_n = (1.0 + i) ** (-n)
    return (annuity_due_pv(n, i) - n * v_n) / i


def decreasing_annuity_immediate_pv(n: int, i: float) -> float:
    """Arithmetic decreasing annuity (Da)_{n|i} paying n, n-1, ..., 1."""
    if abs(i) < 1e-12:
        return n * (n + 1) / 2.0
    return (n - annuity_immediate_pv(n, i)) / i


def loan_amortization_schedule(
    principal: float,
    periodic_rate: float,
    n_periods: int,
) -> list[AmortizationRow]:
    """Generate exact level-payment loan amortization schedule."""
    pmt = principal / annuity_immediate_pv(n_periods, periodic_rate)
    bal = principal
    rows: list[AmortizationRow] = []
    for t in range(1, n_periods + 1):
        interest = bal * periodic_rate
        princ_paid = pmt - interest
        bal = max(0.0, bal - princ_paid)
        rows.append(AmortizationRow(t, pmt, interest, princ_paid, bal))
    return rows


def npv(rate: float, cash_flows: Sequence[float]) -> float:
    """Net Present Value of cash flows at times t = 0, 1, ..., N."""
    return sum(cf / ((1.0 + rate) ** t) for t, cf in enumerate(cash_flows))


def irr(cash_flows: Sequence[float], tol: float = 1e-10) -> float:
    """Solve Internal Rate of Return (IRR) via bisection on (-0.99, 5.0)."""
    lo, hi = -0.95, 5.0
    f_lo = npv(lo, cash_flows)
    for _ in range(120):
        mid = 0.5 * (lo + hi)
        f_mid = npv(mid, cash_flows)
        if abs(f_mid) < tol:
            return mid
        if (f_lo > 0 and f_mid > 0) or (f_lo < 0 and f_mid < 0):
            lo, f_lo = mid, f_mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def generate_exam_fm_problem(seed: int | None = None) -> dict[str, str]:
    """Generate a randomized SOA Exam FM / ACT240 practice question with solution."""
    rng = random.Random(seed)
    kind = rng.choice(["loan", "increasing_annuity", "force_of_interest"])
    if kind == "loan":
        l = rng.choice([50_000, 100_000, 250_000])
        n = rng.choice([10, 15, 20])
        i = rng.choice([0.04, 0.05, 0.06, 0.07])
        k = rng.randint(3, n - 2)
        sched = loan_amortization_schedule(l, i, n)
        bal_k = sched[k - 1].ending_balance
        return {
            "topic": "Loan Amortization (Prospective Balance)",
            "question": f"A ${l:,} loan is repaid with {n} level annual end-of-year payments at i = {i:.1%}. Find the level payment and outstanding balance immediately after payment {k}.",
            "solution": f"Payment = {l:,} / a_{{{n}|{i:.1%}}} = ${sched[0].payment:,.2f}; Balance B_{k} = ${bal_k:,.2f}.",
        }
    if kind == "increasing_annuity":
        n = rng.choice([8, 10, 12, 15])
        i = rng.choice([0.04, 0.05, 0.06])
        pv = increasing_annuity_immediate_pv(n, i) * 100.0
        return {
            "topic": "Arithmetic Increasing Annuity",
            "question": f"An annuity-immediate pays $100 at t=1, $200 at t=2, ..., ${100*n} at t={n} with effective annual rate i = {i:.1%}. Find its present value.",
            "solution": f"PV = 100 * (Ia)_{{{n}|{i:.1%}}} = ${pv:,.2f}.",
        }
    i = rng.choice([0.045, 0.06, 0.075, 0.08])
    c = convert_interest(i, m=12)
    return {
        "topic": "Interest Rate Equivalence",
        "question": f"Given effective annual interest rate i = {i:.2%}, compute the force of interest delta, effective discount rate d, and nominal rate convertible monthly i^(12).",
        "solution": f"delta = {c.force_delta:.5%}, d = {c.effective_d:.5%}, i^(12) = {c.nominal_i_m:.5%}.",
    }
