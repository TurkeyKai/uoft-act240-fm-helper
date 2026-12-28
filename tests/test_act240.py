"""Unit tests for uoft-act240-fm-helper."""

from __future__ import annotations

import math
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
    def test_interest_conversion_exact_identities(self) -> None:
        c = convert_interest(0.06, m=12)
        self.assertAlmostEqual(c.effective_i * c.discount_v, c.effective_d, places=12)
        self.assertAlmostEqual(math.exp(c.force_delta), 1.0 + c.effective_i, places=10)
        self.assertAlmostEqual((1.0 + c.nominal_i_m / 12.0) ** 12, 1.0 + c.effective_i, places=10)

    def test_increasing_plus_decreasing_annuity_identity(self) -> None:
        # (Ia)_n + (Da)_n == (n + 1) * a_n
        n, i = 12, 0.05
        lhs = increasing_annuity_immediate_pv(n, i) + decreasing_annuity_immediate_pv(n, i)
        rhs = (n + 1) * annuity_immediate_pv(n, i)
        self.assertAlmostEqual(lhs, rhs, places=10)

    def test_annuity_due_and_immediate_relations(self) -> None:
        n, i = 15, 0.045
        self.assertAlmostEqual(annuity_due_pv(n, i), (1.0 + i) * annuity_immediate_pv(n, i), places=10)
        self.assertAlmostEqual(annuity_due_pv(n, i), 1.0 + annuity_immediate_pv(n - 1, i), places=10)

    def test_loan_amortization_balance_and_monotonic_principal(self) -> None:
        sched = loan_amortization_schedule(100_000.0, 0.05, 15)
        self.assertEqual(len(sched), 15)
        self.assertAlmostEqual(sched[-1].ending_balance, 0.0, places=6)
        self.assertAlmostEqual(sum(r.principal_repaid for r in sched), 100_000.0, places=5)
        for k in range(1, len(sched)):
            self.assertGreater(sched[k].principal_repaid, sched[k - 1].principal_repaid)

    def test_irr_is_exact_root_of_npv(self) -> None:
        cfs = [-1000.0, 300.0, 400.0, 500.0]
        r = irr(cfs)
        self.assertAlmostEqual(npv(r, cfs), 0.0, places=7)
        self.assertGreater(npv(r - 0.02, cfs), 0.0)
        self.assertLess(npv(r + 0.02, cfs), 0.0)

    def test_exam_fm_problem_generator_reproducibility(self) -> None:
        p1 = generate_exam_fm_problem(seed=1)
        p2 = generate_exam_fm_problem(seed=1)
        self.assertEqual(p1, p2)
        self.assertIn("question", p1)


if __name__ == "__main__":
    unittest.main()
