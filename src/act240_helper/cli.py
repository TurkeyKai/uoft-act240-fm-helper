"""CLI for UofT ACT240 / SOA Exam FM Helper."""

from __future__ import annotations

import argparse
from typing import Sequence

from .core import convert_interest, generate_exam_fm_problem, loan_amortization_schedule


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="act240-helper", description="UofT ACT240 & Exam FM Helper CLI.")
    parser.add_argument("--rate", type=float, default=0.06)
    parser.add_argument("--loan", type=float, default=100_000.0)
    parser.add_argument("--periods", type=int, default=10)
    parser.add_argument("--practice", type=int, default=2, help="Number of Exam FM practice problems to generate.")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args(argv)

    conv = convert_interest(args.rate, m=12)
    print(f"=== Interest Equivalence (i={conv.effective_i:.2%}) ===")
    print(f"d={conv.effective_d:.5%} | v={conv.discount_v:.6f} | delta={conv.force_delta:.5%} | i^(12)={conv.nominal_i_m:.5%} | d^(12)={conv.nominal_d_m:.5%}")

    sched = loan_amortization_schedule(args.loan, args.rate, args.periods)
    print(f"\n=== Loan Amortization (${args.loan:,.0f}, n={args.periods}, i={args.rate:.2%}) ===")
    print(f"Level Payment: ${sched[0].payment:,.2f} | Final Balance: ${sched[-1].ending_balance:,.2f}")

    if args.practice > 0:
        print("\n=== Exam FM Practice Problems ===")
        for idx in range(args.practice):
            p = generate_exam_fm_problem(seed=args.seed + idx)
            print(f"[{idx+1}] ({p['topic']}) {p['question']}\n    -> {p['solution']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
