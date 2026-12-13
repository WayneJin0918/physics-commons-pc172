# PC-172 (PC-000172): Exact Global Optimum for the 26-Module SU(4) Contact Clockwork

## Summary of Result

For the 26-module $\mathrm{SU}(4)$ contact-clockwork phase model with $\mathbb{Z}_2$ internal-link selection, one-loop asymptotic freedom, $f_0 = 10^3\ \text{GeV}$, and $F_{51} \ge M_{\mathrm{Pl}} = 2.4 \times 10^{18}\ \text{GeV}$, we construct and prove the **unique global optimum** over **all** finite-dimensional irreducible representations of $\mathrm{SU}(4)$:

- **Fermion representations:**
  - $R_Q = (0, 1, 0) = \mathbf{6} = \wedge^2\mathbf{4}$ ($\dim = 6$, $2C_2 = 5$, $a = 2T(R_Q) = 2$),
  - $R_\psi = (0, 2, 0) = \mathbf{20}' = \mathrm{Sym}^2_0(\mathbf{6})$ ($\dim = 20$, $2C_2 = 12$, $b = 2T(R_\psi) = 16$).
- **Per-module endpoint-period enhancement (exact score):**
  $$\frac{r}{p} = \frac{b}{a} = \frac{16}{2} = 8$$
  (doubling the published record of $4$ from Coy, Frigerio, and Ibe, [arXiv:1706.04529](https://arxiv.org/abs/1706.04529)).
- **Total 26-module endpoint enhancement:**
  $$\frac{F_{51}}{F_0} = 8^{26} = 2^{78} = 302{,}231{,}454{,}903{,}657{,}293{,}676{,}544 \approx 3.0223 \times 10^{23},$$
  an increase by $2^{26} = 67{,}108{,}864\times$ over the published $4^{26}$ benchmark.
- **One-loop asymptotic freedom:** $3\beta_0 = 11 \cdot 4 - 2(2 + 16) = 8 > 0$ ($\beta_0 = 8/3$).
- **Exact endpoint decay constants:**
  $$F_{51}^2 = f_0^2 \cdot \frac{65(64^{26} - 1)}{63} = 94{,}243{,}657{,}169{,}155{,}446{,}114{,}324{,}914{,}808{,}093{,}647{,}100{,}828{,}983{,}425{,}000{,}000\ \text{GeV}^2,$$
  so $F_{51} \approx 3.0699 \times 10^{26}\ \text{GeV} \gg M_{\mathrm{Pl}} = 2.4 \times 10^{18}\ \text{GeV}$, while $F_0 = f_0 \sqrt{\frac{65}{63}(1 - 64^{-26})} \approx 1015.75\ \text{GeV}$.
- **Official checker verdict** (recorded verbatim in `check_output.txt`):
  `valid: true`, `level: "A"`, `milestone: "L3"`, `score: 8`, `exact_objective: "8"`, `improves_record: true`, `three_beta0: 8`.

---

## Theorem: Global Optimality and Uniqueness over All $\mathrm{SU}(4)$ Irreducible Representations

**Theorem.** *Let $R_Q = R(d_1, d_2, d_3)$ and $R_\psi = R(d_1', d_2', d_3')$ be any nontrivial finite-dimensional irreducible representations of $\mathrm{SU}(4)$ (with unbounded Dynkin labels in $\mathbb{Z}_{\ge 0}^3 \setminus \{(0,0,0)\}$), and let $a = 2T(R_Q)$, $b = 2T(R_\psi)$ with $T(\mathbf{4}) = 1/2$. Subject to $b > a > 0$, $a, b \equiv 0 \pmod 2$, and $3\beta_0 = 44 - 2(a + b) > 0$, the per-module enhancement $r/p = b/a$ satisfies*
$$\frac{r}{p} \le 8,$$
*with equality if and only if $(R_Q, R_\psi) = \big((0,1,0),\ (0,2,0)\big)$. This unique maximizer also satisfies the fixed 26-module Planck threshold $F_{51} \ge 2.4 \times 10^{18}\ \text{GeV}$ at $f_0 = 10^3\ \text{GeV}$.*

### Proof

1. **Exact Dynkin-label formulas.** For $R(d_1, d_2, d_3)$ with partition $\lambda = (d_1 + d_2 + d_3,\ d_2 + d_3,\ d_3,\ 0)$, the Weyl dimension formula and quadratic Casimir formula give:
   $$\dim(d_1, d_2, d_3) = \frac{(d_1+1)(d_2+1)(d_3+1)(d_1+d_2+2)(d_2+d_3+2)(d_1+d_2+d_3+3)}{12},$$
   $$2C_2(d_1, d_2, d_3) = \frac{3d_1^2 + 4d_2^2 + 3d_3^2 + 4d_1 d_2 + 4d_2 d_3 + 2d_1 d_3 + 12d_1 + 16d_2 + 12d_3}{4},$$
   $$2T(d_1, d_2, d_3) = \frac{\dim(d_1, d_2, d_3) \cdot 2C_2(d_1, d_2, d_3)}{15}.$$
   (Exact polynomial identity with the Young-diagram formula is independently verified on the unisolvent grid $\{0,\dots,6\}^3$ in `solve_and_prove.py`.)

2. **Strict monotonicity and conjugation symmetry.** Every factor of $\dim(d_1, d_2, d_3)$ is a positive affine polynomial with nonnegative coefficients (with at least three factors strictly increasing in each $d_i$), and every term of $2C_2(d_1, d_2, d_3)$ has a strictly positive coefficient. Hence $2T(d_1, d_2, d_3)$ is strictly increasing in each coordinate $d_1, d_2, d_3 \ge 0$, and satisfies conjugation symmetry $2T(d_1, d_2, d_3) = 2T(d_3, d_2, d_1)$.

3. **Hard index bound.** One-loop asymptotic freedom requires $44 - 2(a + b) > 0$, i.e. $a + b < 22$. Since $a, b \in 2\mathbb{Z}_{>0}$, both $a \ge 2$ and $a + b$ is even, forcing:
   $$a + b \le 20 \implies b \le 20 - a \le 18.$$

4. **Complete classification of all $\mathrm{SU}(4)$ irreps with $2T(R) \le 18$.** By strict monotonicity, any $(d_1, d_2, d_3) \in \mathbb{Z}_{\ge 0}^3$ componentwise dominating any of the following 10 minimal forbidden triples satisfies $2T > 18$:
   - $(3,0,0), (0,0,3)$: $\dim = 20,\ 2C_2 = 63/4,\ 2T = 21 > 18$;
   - $(0,3,0)$: $\dim = 50,\ 2C_2 = 21,\ 2T = 70 > 18$;
   - $(2,0,1), (1,0,2)$: $\dim = 36,\ 2C_2 = 55/4,\ 2T = 33 > 18$;
   - $(2,1,0), (0,1,2)$: $\dim = 45,\ 2C_2 = 16,\ 2T = 48 > 18$;
   - $(1,2,0), (0,2,1)$: $\dim = 60,\ 2C_2 = 71/4,\ 2T = 71 > 18$;
   - $(1,1,1)$: $\dim = 64,\ 2C_2 = 15,\ 2T = 64 > 18$.

   Eliminating all triples dominating this antichain leaves **exactly 9** nontrivial $\mathrm{SU}(4)$ irreducible representations with $2T(R) \le 18$:

   | Dynkin label | Irrep | $\dim$ | $2C_2$ | $2T(R)$ | $\mathbb{Z}_2$ admissible? |
   |---|---|---:|---:|---:|---|
   | $(1,0,0), (0,0,1)$ | $\mathbf{4}, \overline{\mathbf{4}}$ | $4$ | $15/4$ | $1$ | No (odd) |
   | $(0,1,0)$ | $\mathbf{6} = \wedge^2\mathbf{4}$ | $6$ | $5$ | $2$ | Yes |
   | $(2,0,0), (0,0,2)$ | $\mathbf{10}, \overline{\mathbf{10}}$ | $10$ | $9$ | $6$ | Yes |
   | $(1,0,1)$ | $\mathbf{15} = \mathrm{Adj}$ | $15$ | $8$ | $8$ | Yes |
   | $(1,1,0), (0,1,1)$ | $\mathbf{20}, \overline{\mathbf{20}}$ | $20$ | $39/4$ | $13$ | No (odd) |
   | $(0,2,0)$ | $\mathbf{20}' = \mathrm{Sym}^2_0(\mathbf{6})$ | $20$ | $12$ | $16$ | Yes |

   Thus the complete set of realizable even indices $\le 18$ is $\{2, 6, 8, 16\}$; notably $2T = 18$ is not realized by any $\mathrm{SU}(4)$ irrep.

5. **Complete enumeration of admissible pairs and uniqueness.** There are exactly 6 ordered pairs $(R_Q, R_\psi)$ satisfying $b > a > 0$, $a, b \in 2\mathbb{Z}$, and $a + b < 22$:

   | $R_Q$ ($2T$) | $R_\psi$ ($2T$) | $r/p = b/a$ | $3\beta_0$ | $F_{51}$ at $N = 26$ | $F_{51} \ge M_{\mathrm{Pl}}$? |
   |---|---|---:|---:|---:|---|
   | $(0,1,0)$ ($2$) | $(0,2,0)$ ($16$) | **$8$** | $8$ | $3.070 \times 10^{26}\ \text{GeV}$ | **Yes (Unique optimum)** |
   | $(0,1,0)$ ($2$) | $(1,0,1)$ ($8$) | $4$ | $24$ | $4.794 \times 10^{18}\ \text{GeV}$ | Yes (Published record) |
   | $(0,1,0)$ ($2$) | $(2,0,0)$ or $(0,0,2)$ ($6$) | $3$ | $28$ | $2.842 \times 10^{15}\ \text{GeV}$ | No |
   | $(2,0,0)$ or $(0,0,2)$ ($6$) | $(1,0,1)$ ($8$) | $4/3$ | $16$ | $3.348 \times 10^{6}\ \text{GeV}$ | No |

   (Pairs with $a \in \{6, 8\}$ and $b = 16$ fail asymptotic freedom since $6 + 16 = 22$ and $8 + 16 = 24$.) Therefore $r/p \le 8$, achieved uniquely by $((0,1,0), (0,2,0))$.

6. **Exact kernel and decay constants for $((0,1,0), (0,2,0))$.** With $(a, b) = (2, 16)$, we have $p = 1$, $r = 8$. The $51 \times 52$ integer matrix $D$ has 26 anomaly rows $2e_{2j} + 16e_{2j+1}$ and 25 link rows $e_{2j+1} - e_{2j+2}$, giving $\operatorname{rank}(D) = 51$ and primitive integer kernel generator $w = (u_0, u_1, u_1, u_2, \dots, u_{25}, u_{26})$ with $u_j = (-1)^j 8^{26-j}$ ($w_0 = 8^{26}$, $w_{51} = 1$, $\gcd(w) = 1$). Its exact squared Euclidean norm is:
   $$\sum_{i=0}^{51} w_i^2 = \sum_{j=0}^{25} \left(64^{26-j} + 64^{25-j}\right) = 65\sum_{k=0}^{25} 64^k = \frac{65(64^{26} - 1)}{63}.$$
   Hence $F_{51}^2 = f_0^2 \cdot \frac{65(64^{26}-1)}{63} > M_{\mathrm{Pl}}^2$. $\blacksquare$

---

## Novelty Against Cited Literature & Physical Caveats

- **Comparison with Coy, Frigerio, and Ibe ([arXiv:1706.04529](https://arxiv.org/abs/1706.04529); [JHEP 10 (2017) 002](https://doi.org/10.1007/JHEP10(2017)002)):** Section III A (Eqs. (45)–(46) in the arXiv version; Sec. 3.1, Eqs. (3.18)–(3.19) in JHEP) presents only two illustrative contact-connection examples: $(\mathbf{A}_2, \mathbf{Adj})$ in $\mathrm{SU}(4)$ with $q = -4$, and $(\mathbf{A}_2, \mathbf{A}_3)$ in $\mathrm{SU}(11)$ with $q = -4$. The paper does not scan all irreducible representations of $\mathrm{SU}(4)$ and does not consider $(0,2,0) = \mathbf{20}'$ or $q = -8$.
- **Comparison with Arzate and Iascau ([arXiv:2610.30773](https://arxiv.org/abs/2610.30773)):** Studies a chiral gauged $\mathrm{U}(1)$ extension of the scalar clockwork in a Nelson–Barr relaxion framework (Sec. 3 and Appendix A.2), not $\mathrm{SU}(4)$ dynamical contact-clockwork fermion representations.
- **Representation-theoretic structure and IR dynamics caveat:** Like the published $(\mathbf{6}, \mathbf{15})$ pair, both $\mathbf{6} = (0,1,0)$ and $\mathbf{20}' = (0,2,0)$ are strictly real representations of $\mathrm{SO}(6) \cong \mathrm{SU}(4)/\mathbb{Z}_2$ (zero $N$-ality mod 2). At two loops, the gauge beta function for $\mathrm{SU}(4)$ with one Dirac fermion in $\mathbf{6}$ and one in $\mathbf{20}'$ has $b_0 = 8/3$ and $b_1 = -782/3$, which exhibits a formal two-loop IR fixed point at $\alpha_* = -4\pi b_0 / b_1 \approx 0.129$ (compared to the naive ladder chiral-breaking estimate $\alpha_c(\mathbf{20}') = \pi / (3 C_2(\mathbf{20}')) = \pi/18 \approx 0.175$, whereas $(\mathbf{6}, \mathbf{15})$ has $\alpha_* \approx 3.87 \gg \alpha_c(\mathbf{15}) \approx 0.262$). Consistent with the scope of the registered V2 model—which enforces one-loop asymptotic freedom and conditions on assumed confinement and the leading singlet phase EFT—non-perturbative verification of chiral condensation, higher-dimension operator suppression, and a compatible inflationary relaxion cosmology remain open physical requirements of the full PC-172 problem.

---

## Sources Opened and Verified

All sources below were opened and verified directly via HTTPS during this work:

1. R. Coy, M. Frigerio, and M. Ibe, *Dynamical Clockwork Axions*, arXiv:1706.04529 (<https://arxiv.org/abs/1706.04529>), published in JHEP 10 (2017) 002 (<https://doi.org/10.1007/JHEP10(2017)002>). (Abstract, DOI redirect, and full LaTeX source inspected, specifically Secs. III A and IV B.)
2. P. W. Graham, D. E. Kaplan, and S. Rajendran, *Cosmological Relaxation of the Electroweak Scale*, Phys. Rev. Lett. 115, 221801 (2015), arXiv:1504.07551 (<https://arxiv.org/abs/1504.07551>).
3. N. Craig et al., *Snowmass Theory Frontier Report*, arXiv:2211.05772 (<https://arxiv.org/abs/2211.05772>).
4. A. Banerjee, J. Eby, and G. Perez, *From axion quality and naturalness problems to a high-quality $\mathbb{Z}_N$ QCD relaxion*, Phys. Rev. D 107, 115011 (2023), arXiv:2210.05690 (<https://arxiv.org/abs/2210.05690>). (Abstract and source inspected for $M_{\mathrm{Pl}} = 2.4 \times 10^{18}\ \text{GeV}$.)
5. C. Arzate and J. Iascau, *A Chiral Nelson-Barr Relaxion*, arXiv:2610.30773 (<https://arxiv.org/abs/2610.30773>). (Abstract and full LaTeX source inspected.)

---

## Files and Reproduction

- `solve_and_prove.py` — Self-contained Python 3 script (standard library only) that proves global optimality over all $\mathrm{SU}(4)$ irreps, cross-checks $[0, 12]^3$, verifies the integer kernel and closed-form decay constants, and writes `submission/clockwork.json`.
- `submission/clockwork.json` — Exact V2 certificate (`q_dynkin = [0, 1, 0]`, `psi_dynkin = [0, 2, 0]`, and 51 sparse matrix rows).
- `check_output.txt` — Verbatim stdout from the isolated official checker run.
- `log.md` — Chronological work log.

### Reproduction commands

```bash
# 1. Re-run the algebraic optimality proof and regenerate submission/clockwork.json
python3 solve_and_prove.py

# 2. Verify with a fresh isolated copy of the official checker
#    (run from this directory; replace <verifier_dir> with the directory containing check.py and records.json)
SOL_DIR="$(pwd -P)"
rm -rf /tmp/pc172-check && mkdir -p /tmp/pc172-check
cp -r <verifier_dir>/* /tmp/pc172-check/
(cd /tmp/pc172-check && python3 -I check.py "$SOL_DIR/submission")
```
