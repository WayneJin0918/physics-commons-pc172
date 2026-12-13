#!/usr/bin/env python3
"""Exact first-principles solver and global optimality proof for PC-172 (PC-000172).

Problem:
  Maximize the per-module endpoint-period enhancement r/p = T(R_psi)/T(R_Q)
  in the 26-module SU(4) contact-clockwork phase model with:
    - N = 26 identical SU(4) modules, each containing two vectorlike Dirac
      fermions in nontrivial irreducible representations R_Q, R_psi;
    - a = 2 T(R_Q), b = 2 T(R_psi) with T(4) = 1/2;
    - directional enhancement: b > a > 0;
    - Z_2 internal-link anomaly cancellation: a == 0 (mod 2), b == 0 (mod 2);
    - one-loop asymptotic freedom: 3*beta_0 = 11*4 - 2*(a + b) > 0;
    - fixed 51x52 integer phase-locking matrix D and long-harmonic decay
      constant F_51 >= M_Pl = 2.4e18 GeV at f_0 = 10^3 GeV.

This script:
  1. Verifies the exact polynomial identities for dim(d1,d2,d3) and 2*C_2(d1,d2,d3)
     for SU(4) irreducible representations against the Young-diagram formulas.
  2. Proves global optimality and uniqueness of (R_Q, R_psi) = ((0,1,0), (0,2,0))
     (i.e. 6 = wedge^2(4) and 20' = Sym^2_0(6)) with per-module enhancement 8
     over ALL finite-dimensional irreducible representations of SU(4) (unbounded
     Dynkin labels), and cross-checks exhaustively over [0, 12]^3.
  3. Explicitly constructs the 51x52 integer matrix D, verifies rank(D) = 51 and
     the primitive integer kernel generator w, checks closed-form squared decay
     constants against direct summation, and writes submission/clockwork.json.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

MODULES = 26
COLOURS = 4
SITE_DECAY_GEV = 1_000
PLANCK_GEV = 2_400_000_000_000_000_000


def irrep_young(labels: tuple[int, int, int]) -> tuple[int, Fraction, int]:
    """Compute (dim, 2*C_2, 2*T) from the SU(4) Young diagram partition."""
    d1, d2, d3 = labels
    lengths = [d1 + d2 + d3, d2 + d3, d3, 0]
    boxes = sum(lengths)
    dim = Fraction(1)
    for i in range(COLOURS):
        for j in range(i + 1, COLOURS):
            dim *= Fraction(lengths[i] - lengths[j] + j - i, j - i)
    twice_c2 = (
        COLOURS * boxes
        - Fraction(boxes * boxes, COLOURS)
        + sum(length * (length - 2 * i - 1) for i, length in enumerate(lengths))
    )
    twice_t = dim * twice_c2 / (COLOURS**2 - 1)
    assert dim.denominator == 1 and twice_t.denominator == 1
    return dim.numerator, twice_c2, twice_t.numerator


def irrep_dynkin_poly(labels: tuple[int, int, int]) -> tuple[int, Fraction, int]:
    """Compute (dim, 2*C_2, 2*T) from closed-form Dynkin-label polynomials."""
    d1, d2, d3 = labels
    dim = Fraction(
        (d1 + 1)
        * (d2 + 1)
        * (d3 + 1)
        * (d1 + d2 + 2)
        * (d2 + d3 + 2)
        * (d1 + d2 + d3 + 3),
        12,
    )
    twice_c2 = Fraction(
        3 * d1 * d1
        + 4 * d2 * d2
        + 3 * d3 * d3
        + 4 * d1 * d2
        + 4 * d2 * d3
        + 2 * d1 * d3
        + 12 * d1
        + 16 * d2
        + 12 * d3,
        4,
    )
    twice_t = dim * twice_c2 / 15
    assert dim.denominator == 1 and twice_t.denominator == 1
    return dim.numerator, twice_c2, twice_t.numerator


def verify_polynomial_identity() -> None:
    """Confirm exact equality of Young and Dynkin formulas on a unisolvent grid.

    Since dim is degree <= 6 (degree <= 3 in each variable) and 2*C_2 is degree 2,
    agreement on all (d1, d2, d3) in {0, ..., 6}^3 proves algebraic identity of
    both polynomials over Q[d1, d2, d3].
    """
    for d1 in range(7):
        for d2 in range(7):
            for d3 in range(7):
                assert irrep_young((d1, d2, d3)) == irrep_dynkin_poly((d1, d2, d3))


def build_charge_matrix(a: int, b: int, modules: int = MODULES) -> list[list[int]]:
    """Build the 51 sparse rows [col_1, col_2, charge_1, charge_2]."""
    rows = [[2 * j, 2 * j + 1, a, b] for j in range(modules)]
    rows.extend([2 * j + 1, 2 * j + 2, 1, -1] for j in range(modules - 1))
    return rows


def analyze_pair(
    q_dynkin: tuple[int, int, int], psi_dynkin: tuple[int, int, int]
) -> dict[str, object]:
    """Compute exact clockwork winding, decay constants, and beta coefficients."""
    dim_q, tc2_q, a = irrep_young(q_dynkin)
    dim_p, tc2_p, b = irrep_young(psi_dynkin)
    three_beta0 = 11 * COLOURS - 2 * (a + b)

    g = math.gcd(a, b)
    p, r = a // g, b // g
    site = [(-p) ** j * r ** (MODULES - j) for j in range(MODULES + 1)]
    winding = [site[j + offset] for j in range(MODULES) for offset in (0, 1)]
    matrix = build_charge_matrix(a, b)

    # Verify D * w = 0 and primitivity gcd(w) = 1.
    assert math.gcd(*winding) == 1
    assert all(c1 * winding[i] + c2 * winding[j] == 0 for i, j, c1, c2 in matrix)

    # Verify rank(D) = 51 directly via upper-triangular row structure:
    # Columns 0..50 each have a nonzero pivot in the alternating chain of equations
    # linking theta_k to theta_{k+1}, uniquely expressing all theta_0..theta_50 in
    # terms of theta_51.
    ratio_chain = [Fraction(1)] * (2 * MODULES)
    for k in range(2 * MODULES - 2, -1, -1):
        if k % 2 == 0:
            # a * theta_k + b * theta_{k+1} = 0
            ratio_chain[k] = Fraction(-b, a) * ratio_chain[k + 1]
        else:
            # theta_k - theta_{k+1} = 0
            ratio_chain[k] = ratio_chain[k + 1]
    assert all(
        ratio_chain[i] == Fraction(winding[i], winding[-1]) for i in range(2 * MODULES)
    )

    sum_w_sq = sum(n * n for n in winding)
    length_sq = SITE_DECAY_GEV**2 * sum_w_sq
    long_sq = Fraction(length_sq, winding[-1] ** 2)
    short_sq = Fraction(length_sq, winding[0] ** 2)
    gear = Fraction(r, p)

    # Standard two-loop Yang-Mills beta coefficient b1 for physical context.
    cg = Fraction(COLOURS)
    tq, tp = Fraction(a, 2), Fraction(b, 2)
    c2q, c2p = tc2_q / 2, tc2_p / 2
    b0 = Fraction(11, 3) * cg - Fraction(4, 3) * (tq + tp)
    b1 = (
        Fraction(34, 3) * cg**2
        - (Fraction(20, 3) * cg + 4 * c2q) * tq
        - (Fraction(20, 3) * cg + 4 * c2p) * tp
    )

    return {
        "q_dynkin": list(q_dynkin),
        "psi_dynkin": list(psi_dynkin),
        "dim_q": dim_q,
        "dim_psi": dim_p,
        "a": a,
        "b": b,
        "p": p,
        "r": r,
        "gear": gear,
        "three_beta0": three_beta0,
        "b0": b0,
        "b1": b1,
        "winding": winding,
        "sum_w_sq": sum_w_sq,
        "long_sq": long_sq,
        "short_sq": short_sq,
        "meets_planck": long_sq >= PLANCK_GEV**2,
        "matrix": matrix,
    }


def prove_global_optimality() -> dict[str, object]:
    """Prove exact global optimality over all SU(4) irreps and cross-check [0,12]^3."""
    verify_polynomial_identity()

    # Step 1: Asymptotic freedom 44 - 2(a+b) > 0 with even positive a, b implies:
    #   a >= 2 and a + b <= 20  ==>  b <= 18.
    upper_bound_2t = 18

    # Step 2: Strict monotonicity of 2T(d1, d2, d3) in each d_i >= 0 implies:
    #   Any irrep dominating any of the following minimal forbidden labels has 2T > 18.
    minimal_forbidden = [
        (3, 0, 0),
        (0, 0, 3),
        (0, 3, 0),
        (2, 0, 1),
        (1, 0, 2),
        (2, 1, 0),
        (0, 1, 2),
        (1, 2, 0),
        (0, 2, 1),
        (1, 1, 1),
    ]
    print("Minimal forbidden Dynkin labels (each gives 2T > 18):")
    for lbl in minimal_forbidden:
        dim, tc2, t2 = irrep_young(lbl)
        assert t2 > upper_bound_2t
        print(f"  {lbl}: dim={dim:2d}, 2C2={str(tc2):>5s}, 2T={t2:2d} > 18")

    # Every triple in Z_{>=0}^3 not componentwise >= any minimal_forbidden triple
    # must lie in {0, 1, 2}^3 and fail all forbidden lower bounds.
    surviving: list[tuple[int, int, tuple[int, int, int], Fraction]] = []
    for d1 in range(3):
        for d2 in range(3):
            for d3 in range(3):
                if (d1, d2, d3) == (0, 0, 0):
                    continue
                dominated = any(
                    d1 >= f1 and d2 >= f2 and d3 >= f3
                    for f1, f2, f3 in minimal_forbidden
                )
                dim, tc2, t2 = irrep_young((d1, d2, d3))
                if dominated:
                    assert t2 > upper_bound_2t
                else:
                    assert t2 <= upper_bound_2t
                    surviving.append((t2, dim, (d1, d2, d3), tc2))

    # Independent exhaustive cross-check over the full checker box [0, 12]^3.
    box_check = []
    for d1 in range(13):
        for d2 in range(13):
            for d3 in range(13):
                if (d1, d2, d3) == (0, 0, 0):
                    continue
                dim, tc2, t2 = irrep_young((d1, d2, d3))
                if t2 <= upper_bound_2t:
                    box_check.append((t2, dim, (d1, d2, d3), tc2))
    surviving.sort()
    box_check.sort()
    assert surviving == box_check
    assert len(surviving) == 9

    print("\nComplete list of ALL SU(4) irreps with 2T(R) <= 18 (9 irreps total):")
    for t2, dim, lbl, tc2 in surviving:
        parity = "even" if t2 % 2 == 0 else "odd (excluded by Z2)"
        print(f"  {lbl}: dim={dim:2d}, 2C2={str(tc2):>5s}, 2T={t2:2d} [{parity}]")

    even_irreps = [item for item in surviving if item[0] % 2 == 0]
    even_indices = sorted({item[0] for item in even_irreps})
    assert even_indices == [2, 6, 8, 16]
    print(f"\nRealizable even 2T(R) <= 18: {even_indices} (note: 18 is NOT realizable).")

    # Enumerate ALL admissible pairs over all SU(4) irreps.
    candidates = []
    for a, _, dq, _ in even_irreps:
        for b, _, dp, _ in even_irreps:
            if b > a and a + b < 22:
                candidates.append(analyze_pair(dq, dp))

    candidates.sort(key=lambda c: (-c["gear"], c["a"], c["b"]))
    assert len(candidates) == 6

    print("\nAll 6 admissible (R_Q, R_psi) pairs with b>a>0, a,b even, 3*beta0>0:")
    for c in candidates:
        f51_gev = math.sqrt(float(c["long_sq"]))
        print(
            f"  gear={str(c['gear']):>4s} | R_Q={c['q_dynkin']} (2T={c['a']:2d}) | "
            f"R_psi={c['psi_dynkin']} (2T={c['b']:2d}) | 3*b0={c['three_beta0']:2d} | "
            f"M_Pl_ok={str(c['meets_planck']):5s} | F_51={f51_gev:.4e} GeV"
        )

    planck_valid = [c for c in candidates if c["meets_planck"]]
    assert len(planck_valid) == 2

    best = planck_valid[0]
    assert best["q_dynkin"] == [0, 1, 0]
    assert best["psi_dynkin"] == [0, 2, 0]
    assert best["gear"] == Fraction(8, 1)

    # Verify closed-form norm identity: sum(w_i^2) = 65 * (64^26 - 1) / 63.
    closed_form_sum_sq = Fraction(65 * (64**MODULES - 1), 63)
    assert closed_form_sum_sq.denominator == 1
    assert best["sum_w_sq"] == closed_form_sum_sq.numerator

    # Verify strict optimality and uniqueness among all admissible pairs.
    for other in candidates[1:]:
        assert best["gear"] > other["gear"]

    return best


def main() -> None:
    best = prove_global_optimality()

    out_dir = Path(__file__).resolve().parent / "submission"
    out_dir.mkdir(parents=True, exist_ok=True)
    cert_path = out_dir / "clockwork.json"

    certificate = {
        "q_dynkin": best["q_dynkin"],
        "psi_dynkin": best["psi_dynkin"],
        "matrix": best["matrix"],
    }
    cert_path.write_text(json.dumps(certificate, indent=2) + "\n", encoding="utf-8")

    f51 = math.sqrt(float(best["long_sq"]))
    f0 = math.sqrt(float(best["short_sq"]))
    print("\n=== PROVED GLOBAL OPTIMUM (UNIQUE OVER ALL SU(4) IRREPS) ===")
    print(f"R_Q   = {best['q_dynkin']} (dim {best['dim_q']}, 2T = {best['a']})")
    print(f"R_psi = {best['psi_dynkin']} (dim {best['dim_psi']}, 2T = {best['b']})")
    print(f"Per-module enhancement r/p = {best['gear']}")
    print(f"Total 26-module ratio F_51/F_0 = 8^26 = {8**MODULES}")
    print(f"3*beta_0 = {best['three_beta0']} (b0 = {best['b0']}, b1 = {best['b1']})")
    print(f"F_51 = {f51:.6e} GeV (>= M_Pl = {PLANCK_GEV:.1e} GeV)")
    print(f"F_0  = {f0:.6f} GeV")
    print(f"Wrote certificate to {cert_path}")


if __name__ == "__main__":
    main()
