"""Unit tests for uoft-act240-fm-helper."""

from __future__ import annotations

import unittest

from act240_helper import (
    annuity_due_pv,
    annuity_immediate_pv,
    convert_interest,
    decreasing_annuity_immediate_pv,
    generate_exam_fm_problem,
    increasing_annuity_immediate_pv,
    irr,
    loan_amortization_schedule,
    npv,
)


class TestACT240Helper(unittest.TestCase):
    def test_interest_and_annuity_identities(self) -> None:
        c = convert_interest(0.06, m=12)
        self.assertAlmostEqual(c.effective_i * c.discount_v, c.effective_d, places=12)
        # (Ia)_n + (Da)_n == (n + 1) * a_n
        n, i = 12, 0.05
        lhs = increasing_annuity_immediate_pv(n, i) + decreasing_annuity_immediate_pv(n, i)
        rhs = (n + 1) * annuity_immediate_pv(n, i)
        self.assertAlmostEqual(lhs, rhs, places=10)
        self.assertAlmostEqual(annuity_due_pv(n, i), (1 + i) * annuity_immediate_pv(n, i), places=10)

    def test_loan_amortization_and_irr(self) -> None:
        sched = loan_amortization_schedule(100_000.0, 0.05, 15)
        self.assertEqual(len(sched), 15)
        self.assertAlmostEqual(sched[-1].ending_balance, 0.0, places=6)
        self.assertAlmostEqual(sum(r.principal_repaid for r in sched), 100_000.0, places=5)

        cfs = [-1000.0, 300.0, 400.0, 500.0]
        r = irr(cfs)
        self.assertAlmostEqual(npv(r, cfs), 0.0, places=7)
        prob = generate_exam_fm_problem(seed=1)
        self.assertIn("question", prob)


if __name__ == "__main__":
    unittest.main()
