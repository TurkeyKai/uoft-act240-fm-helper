# ACT240 & SOA Exam FM — Step-by-Step Worked Examples & Study Walkthrough
# 多伦多大学 ACT240 / SOA Exam FM 手把手分步解题与复习手册

> **How to Use This Guide | 使用方法**  
> Read each problem, try **Step 1 (Timeline & Identification)** on scratch paper first, then compare with the exact algebraic steps, **BA II Plus calculator keystrokes**, and **Python verification command** from this repository.  
> 建议先看题干自己在草稿纸上画时间轴（Step 1），再核对分步公式推导、BA II Plus 金融计算器按键流程以及本仓库的 Python 验算代码。

---

## Walkthrough 1: Interest Rate Equivalence Chain (利率等价链分步换算)

**Problem**: A Canadian mortgage quotes a nominal interest rate of $6\%$ compounded semi-annually ($i^{(2)} = 6\%$). Find: (a) the annual effective interest rate $i$, (b) the effective monthly rate $j$, (c) the force of interest $\delta$, and (d) the effective annual discount rate $d$.  
**题目**：某加拿大房贷报价名义半年复利率 $i^{(2)} = 6\%$，求年有效利率 $i$、月有效利率 $j$、利息力 $\delta$ 及年有效贴现率 $d$。

- **Step 1 — Write the universal 1-year equivalence equation (写出 1 年万能等价链)**:
  $$1 + i = \left(1 + \frac{i^{(2)}}{2}\right)^2 = (1 + j)^{12} = e^{\delta} = \frac{1}{1 - d}$$
- **Step 2 — Solve annual effective rate $i$ (求年有效利率)**:
  $$i = (1 + 0.03)^2 - 1 = 1.0609 - 1 = 6.09\%$$
- **Step 3 — Solve monthly effective rate $j$ (求月有效利率，注意加拿大房贷考点！)**:
  $$j = (1.0609)^{1/12} - 1 = 0.493862\% \quad (\text{NOT } 6\%/12 = 0.5\%!)$$
- **Step 4 — Solve $\delta$ and $d$ (求利息力与有效贴现率)**:
  $$\delta = \ln(1.0609) = 5.91176\%, \qquad d = \frac{i}{1+i} = \frac{0.0609}{1.0609} = 5.74041\%$$
- **Step 5 — Verify in Python**:
  ```bash
  PYTHONPATH=src python3 -c "from act240_helper import convert_interest; print(convert_interest(0.0609, m=12))"
  ```

---

## Walkthrough 2: Deferred & Increasing Annuities (递延年金与等差递增年金)

**Problem**: An investment pays $\$100$ at $t=3$, $\$200$ at $t=4$, ..., up to $\$1,000$ at $t=12$. Find its Present Value at $t=0$ assuming $i = 5\%$ effective annually.  
**题目**：一笔投资在 $t=3,4,\dots,12$ 分别支付 $\$100, \$200, \dots, \$1,000$，年有效利率 $5\%$，求 $t=0$ 时刻的现值。

- **Step 1 — Draw the timeline and locate the natural valuation date (画时间轴找自然估值点)**:
  - There are $n = 12 - 3 + 1 = 10$ payments ($100 \times 1, 2, \dots, 10$).
  - Standard $(Ia)_{\overline{10}|0.05}$ values payments occurring at $t=1,\dots,10$ back to $t=0$ (one period **before** the first payment).
  - Since our first payment is at $t=3$, $100 \cdot (Ia)_{\overline{10}|0.05}$ lands at **$t = 2$**!
- **Step 2 — Compute $(Ia)_{\overline{10}|0.05}$ at $t=2$ (计算 $t=2$ 时刻现值)**:
  $$a_{\overline{10}|0.05} = \frac{1 - 1.05^{-10}}{0.05} = 7.721735, \quad \ddot{a}_{\overline{10}|0.05} = 1.05 \times 7.721735 = 8.107822$$
  $$(Ia)_{\overline{10}|0.05} = \frac{\ddot{a}_{\overline{10}|} - 10 v^{10}}{0.05} = \frac{8.107822 - 10(0.613913)}{0.05} = 39.37378$$
  $$\text{PV}_{t=2} = 100 \times 39.37378 = \$3,937.38$$
- **Step 3 — Discount 2 extra years from $t=2$ to $t=0$ (再折现 2 期回到 $t=0$)**:
  $$\text{PV}_{t=0} = 3,937.38 \times (1.05)^{-2} = \$3,571.32$$
- **Step 4 — Verify in Python**:
  ```bash
  PYTHONPATH=src python3 -c "from act240_helper import increasing_annuity_immediate_pv; print(round(100 * increasing_annuity_immediate_pv(10, 0.05) / 1.05**2, 2))"
  ```

---

## Walkthrough 3: Loan Amortization — Prospective vs. Retrospective Balance (贷款余额双法校验)

**Problem**: A $\$100,000$ loan at $i = 6\%$ is repaid over $10$ years with level annual payments. Find the remaining balance $B_4$ right after the 4th payment, and the principal repaid in Year 5.  
**题目**：$\$100,000$ 贷款，年利率 $6\%$，10 年等额本息还款。求第 4 年还款后的剩余本金 $B_4$，以及第 5 年偿还的本金 $PR_5$。

- **Step 1 — Solve level annual payment $P$ (求每期还款额)**:
  $$P = \frac{100,000}{a_{\overline{10}|0.06}} = \frac{100,000}{7.360087} = \$13,586.80$$
  *(BA II Plus: `10 N`, `6 I/Y`, `100000 PV`, `0 FV`, `CPT PMT` $\rightarrow -13,586.80$)*
- **Step 2 — Prospective method for $B_4$ (未来法求剩余本金 — 剩余 6 期还款的现值)**:
  $$B_4 = P \cdot a_{\overline{6}|0.06} = 13,586.80 \times 4.917324 = \$66,810.70$$
- **Step 3 — Split Year 5 payment into Interest $I_5$ and Principal $PR_5$ (拆分第 5 期利息与本金)**:
  $$I_5 = B_4 \times 0.06 = \$4,008.64, \qquad PR_5 = P - I_5 = 13,586.80 - 4,008.64 = \$9,578.16$$
- **Step 4 — Shortcut check (几何增长捷径)**: $PR_k = PR_1 \cdot (1+i)^{k-1} = 7,586.80 \times 1.06^4 = \$9,578.16$!
- **Step 5 — Verify in Python**:
  ```bash
  PYTHONPATH=src python3 -c "from act240_helper import loan_amortization_schedule; s=loan_amortization_schedule(100000,0.06,10); print('B4:', round(s[3].ending_balance,2), 'PR5:', round(s[4].principal_repaid,2))"
  ```

---

## Walkthrough 4: Project NPV, IRR & Multiple-Sign Pitfall (净现值与内部收益率)

**Problem**: A project requires $-\$1,000$ today and returns $+\$300, +\$400, +\$500$ at $t=1, 2, 3$. Should you accept it if the cost of capital is $8\%$?
- **Step 1 — Compute NPV at $r = 8\%$**:
  $$\text{NPV}(8\%) = -1000 + \frac{300}{1.08} + \frac{400}{1.08^2} + \frac{500}{1.08^3} = +\$17.64 > 0 \implies \text{Accept!}$$
- **Step 2 — Solve exact IRR where $\text{NPV}(\text{IRR}) = 0$**:
  $$\text{IRR} = 8.8963\% > 8\% \quad (\text{Confirms Accept})$$
- **Exam Trap (考场避坑)**: If cash flows change signs **more than once** (e.g., `[-100, +230, -132]`), Descartes' Rule of Signs warns there can be **multiple IRRs** — always rely on **NPV** in that case!

---

## Walkthrough 5: Pre-Exam Checklist (ACT240 / Exam FM 考前核对清单)
1. **Always match interest period to payment frequency** before plugging into `a_n` or BA II Plus.
2. **Check `BGN` vs `END` mode** on your BA II Plus calculator (`2ND BGN 2ND SET`).
3. **Use identities to catch arithmetic errors**:
   - $i \cdot v = d$
   - $\ddot{a}_{\overline{n}|} = (1+i) a_{\overline{n}|} = 1 + a_{\overline{n-1}|}$
   - $(Ia)_{\overline{n}|} + (Da)_{\overline{n}|} = (n+1) a_{\overline{n}|}$
