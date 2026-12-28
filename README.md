# UofT ACT240 & SOA Exam FM Study Helper (Beginner-Friendly Edition)

[![CI](https://github.com/TurkeyKai/uoft-act240-fm-helper/actions/workflows/ci.yml/badge.svg)](https://github.com/TurkeyKai/uoft-act240-fm-helper/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-orange.svg)](LICENSE)

> **Beginner-Friendly Guide (English + 中文详解)**  
> Built for students just starting **University of Toronto ACT240 (Mathematics of Investment & Credit)** or preparing for **SOA Exam FM (Financial Mathematics)**.  
> 专为刚入门多伦多大学 **ACT240（投资与信贷数学）** 或刚开始备考 **SOA Exam FM（金融数学）** 的同学打造的零基础分步学习与计算辅助工具。
>
> 📖 **Full Step-by-Step Worked Examples & BA II Plus Walkthrough | 完整手把手分步解题手册**: [docs/STEP_BY_STEP_GUIDE.md](docs/STEP_BY_STEP_GUIDE.md)

---

## 1. What Does This Tool Help You Learn? | 这个工具帮你掌握什么？

Financial Mathematics is all about answering one core question: **"How much is money received or paid at different points in time worth today?"**  
金融数学的核心问题只有一个：**“在不同时间点收到或支付的钱，折算到今天（或未来某一时刻）到底值多少？”**

This repository gives you **both** an offline browser calculator (`docs/index.html`) and a zero-dependency Python toolkit (`src/act240_helper/`) covering the 4 core pillars of ACT240 / Exam FM:

1. **Interest Rate Equivalence (利率等价换算)**: Converting between effective interest $i$, effective discount $d$, discount factor $v$, force of interest $\delta$, and nominal rates $i^{(m)}, d^{(m)}$.
2. **Annuities (年金现值与终值)**: Level annuities ($a_{\overline{n}|}, \ddot{a}_{\overline{n}|}, s_{\overline{n}|}$) and arithmetic increasing/decreasing annuities ($(Ia)_{\overline{n}|}, (Da)_{\overline{n}|}$).
3. **Loan Amortization Schedules (贷款摊销表)**: Breaking every loan payment into **interest paid** vs. **principal repaid** and tracking the remaining balance $B_t$.
4. **NPV, IRR & Practice Drills (净现值、内部收益率与随机刷题)**: Verifying homework and practicing Exam FM problems with step-by-step solutions.

---

## 2. Step-by-Step Quick Start (Zero Experience Needed) | 零基础运行步骤

### Option A: Use the Offline Web Calculator (No Coding Needed / 无需写代码)
1. **Step 1**: Download or clone this repository to your computer.  
   第一步：将本仓库下载或克隆到本地。
2. **Step 2**: Double-click `docs/index.html` to open it in Chrome, Safari, or Edge.  
   第二步：直接双击打开 `docs/index.html`，无需联网即可在浏览器中实时计算利率换算与各类年金。
3. **Step 3**: Type any effective annual rate $i$ (e.g., `6.0%`), periods $n$ (e.g., `10`), and compounding frequency $m$ (e.g., `12`) — all outputs update automatically.  
   第三步：输入年有效利率、期数和复利次数，所有结果会自动刷新。

### Option B: Run the Python CLI & Practice Generator (命令行运行与刷题)
1. **Step 1**: Open your Terminal (macOS) or PowerShell (Windows) inside this project folder.  
   第一步：在项目文件夹下打开终端。
2. **Step 2**: Run the built-in CLI demo (no `pip install` needed — uses Python standard library only):  
   第二步：直接运行命令行工具（零第三方依赖，无需安装额外包）：
   ```bash
   PYTHONPATH=src python3 -m act240_helper --rate 0.06 --loan 100000 --periods 10 --practice 3
   ```
3. **Step 3**: Run the automated unit tests to verify every formula:  
   第三步：运行单元测试，验证所有公式推导无误：
   ```bash
   PYTHONPATH=src python3 -m unittest discover -s tests -v
   ```

---

## 3. Core Concepts & Step-by-Step Worked Examples | 核心概念与分步推导

### Concept 1: Interest Rate Equivalence (利率等价关系)
In ACT240, the same interest rate can be written in 5 different ways depending on **when** interest is paid (end vs. start of period) and **how often** it compounds ($m$ times per year vs. continuously):

$$1 + i = (1 - d)^{-1} = v^{-1} = e^{\delta} = \left(1 + \frac{i^{(m)}}{m}\right)^m = \left(1 - \frac{d^{(m)}}{m}\right)^{-m}$$

> **中文直观理解**：无论题目给的是名义月利率 $i^{(12)}$、贴现率 $d$ 还是连续复利利息力 $\delta$，只要让“1 块钱存满 1 年后的终值相等”，就能通过上面这条“万能等式链”互相转换。

**Worked Example (分步例题)**: Given effective annual rate $i = 6\%$, find $v, d, \delta, i^{(12)}$:
- **Step 1 (Discount factor / 折现因子)**: $v = \frac{1}{1.06} = 0.943396$ (meaning \$1 received 1 year from now is worth \$0.9434 today).
- **Step 2 (Effective discount rate / 有效贴现率)**: $d = i \cdot v = 0.06 \times 0.943396 = 5.66038\%$.
- **Step 3 (Force of interest / 利息力)**: $\delta = \ln(1.06) = 5.82689\%$.
- **Step 4 (Nominal monthly rate / 名义月复利率)**: $i^{(12)} = 12 \times (1.06^{1/12} - 1) = 5.84106\%$.

---

### Concept 2: Annuity-Immediate vs. Annuity-Due (期末年金 vs 期初年金)
- **Annuity-Immediate ($a_{\overline{n}|i}$ / 期末年金)**: Payments of \$1 occur at the **end** of each period ($t = 1, 2, \dots, n$):
  $$a_{\overline{n}|i} = \frac{1 - v^n}{i}$$
- **Annuity-Due ($\ddot{a}_{\overline{n}|i}$ / 期初年金)**: Payments of \$1 occur at the **beginning** of each period ($t = 0, 1, \dots, n-1$), so every payment is discounted one period less:
  $$\ddot{a}_{\overline{n}|i} = (1 + i) \cdot a_{\overline{n}|i}$$
- **Arithmetic Increasing Annuity ($(Ia)_{\overline{n}|i}$ / 等差递增年金)**: Pays $1, 2, 3, \dots, n$ at $t = 1, 2, \dots, n$:
  $$(Ia)_{\overline{n}|i} = \frac{\ddot{a}_{\overline{n}|i} - n v^n}{i}$$

> **中文记忆技巧**：期末年金 $a_{\overline{n}|}$ 的估值点永远在**第一笔现金流之前 1 期**；期初年金 $\ddot{a}_{\overline{n}|}$ 的估值点就在**第一笔现金流的当天**。两者永远相差一个 $(1+i)$ 倍！

---

### Concept 3: Step-by-Step Loan Amortization (贷款摊销表分步计算)
Suppose you borrow $L = \$100,000$ for $n = 10$ years at $i = 6\%$ effective annual interest, repaid with level end-of-year payments $P$.
- **Step 1 (Solve level payment / 求每期等额还款)**:
  $$P = \frac{L}{a_{\overline{10}|0.06}} = \frac{100,000}{7.360087} = \$13,586.80$$
- **Step 2 (Split Period 1 payment / 拆分第 1 期利息与本金)**:
  - Interest paid: $I_1 = B_0 \cdot i = 100,000 \times 0.06 = \$6,000.00$
  - Principal repaid: $PR_1 = P - I_1 = 13,586.80 - 6,000.00 = \$7,586.80$
  - New remaining balance: $B_1 = B_0 - PR_1 = \$92,413.20$
- **Step 3 (Repeat until $B_{10} = \$0.00$ / 逐期递推直至余额归零)**: Notice how interest shrinks every year while principal repayment grows geometrically by $(1+i)$!

---

## 4. Python API Walkthrough | Python 代码调用示例

```python
from act240_helper import (
    convert_interest,
    annuity_immediate_pv,
    increasing_annuity_immediate_pv,
    loan_amortization_schedule,
    irr,
)

# Step 1: Convert effective annual rate i = 6% (利率等价换算)
conv = convert_interest(effective_i=0.06, m=12)
print(f"Force of interest delta = {conv.force_delta:.5%}, i^(12) = {conv.nominal_i_m:.5%}")

# Step 2: Compute level & increasing annuity PVs (计算水平年金与等差递增年金)
print(f"a_10|6%    = {annuity_immediate_pv(10, 0.06):.5f}")
print(f"(Ia)_10|6% = {increasing_annuity_immediate_pv(10, 0.06):.5f}")

# Step 3: Build a 10-year $100,000 loan amortization schedule (生成贷款摊销表)
schedule = loan_amortization_schedule(principal=100_000, periodic_rate=0.06, n_periods=10)
for row in schedule[:3]:
    print(f"Year {row.period}: Payment=${row.payment:,.2f}, Interest=${row.interest_paid:,.2f}, Principal=${row.principal_repaid:,.2f}, Balance=${row.ending_balance:,.2f}")

# Step 4: Solve IRR for a project cash flow (求解项目内部收益率)
print(f"Project IRR = {irr([-1000, 300, 400, 500]):.4%}")
```

---

## 5. Common Beginner Pitfalls & Exam FM Tips | 新手常见易错点

1. **Nominal vs. Effective Rate Mismatch (名义利率与有效利率混用)**  
   If payments are monthly and the problem says *"6% convertible monthly"*, the monthly effective rate is $j = 0.06 / 12 = 0.5\%$, **NOT** $(1.06)^{1/12} - 1$. Always match the interest period to the payment period!
2. **Off-by-One Valuation Date (估值时点错位 1 期)**  
   Always draw a timeline ($t = 0, 1, 2, \dots, n$) before writing formulas. Remember: $a_{\overline{n}|}$ lands at $t = 0$ if payments start at $t = 1$; if payments start at $t = 3$, then $a_{\overline{n}|}$ lands at $t = 2$, so you must multiply by $v^2$ to reach $t = 0$.
3. **Cross-Check Identities (善用恒等式验算)**  
   In our test suite, we verify $(Ia)_{\overline{n}|} + (Da)_{\overline{n}|} = (n + 1)a_{\overline{n}|}$ — a great sanity check on exams!
