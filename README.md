# UofT ACT240 & SOA Exam FM Study Helper

[![CI](https://github.com/TurkeyKai/uoft-act240-fm-helper/actions/workflows/ci.yml/badge.svg)](https://github.com/TurkeyKai/uoft-act240-fm-helper/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-orange.svg)](LICENSE)

An interactive Python + offline browser study helper built for **University of Toronto ACT240 (Mathematics of Investment & Credit)** and **SOA Exam FM (Financial Mathematics)** by **Kai Teng**.

## Features
- **Interest Rate Conversions**: Effective $i$, effective discount $d$, discount factor $v$, force of interest $\delta$, and nominal rates $i^{(m)}, d^{(m)}$.
- **Annuities**: Level immediate/due ($a_{\overline{n}|}, \ddot{a}_{\overline{n}|}, s_{\overline{n}|}$), arithmetic increasing $(Ia)_{\overline{n}|}$, and decreasing $(Da)_{\overline{n}|}$.
- **Loan Amortization & Cash Flow Analysis**: Full period-by-period principal/interest/balance tables, NPV, and IRR solver.
- **Exam FM Practice Problem Generator**: Generates randomized textbook-style questions with step-by-step solutions.
- **Offline Browser Calculator**: Open `docs/index.html` directly in any browser during lectures or tutorials.

## Quick Start
```bash
PYTHONPATH=src python3 -m act240_helper --rate 0.06 --loan 100000 --periods 10 --practice 3
PYTHONPATH=src python3 -m unittest discover -s tests -v
```
