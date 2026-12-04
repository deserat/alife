"""
No-curvature sign reversal confirmation (#316) + no-curvature fill model (#318)

Session 129. Two questions following from Session 128's 79th mechanism:

#316: Does the no-curvature sign reversal (ratio > 1 at low n, < 1 at high n)
  hold at more (n, decay) combos, or was it a 3-point artifact?
  Session 128 measured 3 combos: (1000, 0.002) ratio=1.02, (1000, 0.008)
  ratio=1.19, (2500, 0.002) ratio=0.88. The reversal at decay=0.002 happens
  between n=1000 and n=2500. We need to map the crossover and confirm it's
  not noise.

#318: Can the no-curvature fill be modeled? Without the curvature channel,
  fill follows a simpler deposit/decay balance. The focal bias's
  concentration effect (without the curvature channel's surface-area
  routing) might be analytically tractable: fill ≈ f(n, decay, bias).

METHODOLOGY:
  - No boundary (hetero, g=0) for all runs.
  - No curvature (curve_follow=0, deposit_prob_gain=0, excavate_prob_gain=0).
  - 6 (n, decay) combos × 4 seeds × 2 biases = 48 runs.
  - Determinism verified by running one combo twice and diffing.
  - #316: measure the ratio fill(0.5)/fill(0.3) at each combo.
  - #318: fit the no-curvature fill to candidate formulas.
"""

import os
import sys
import json
import time
import numpy as np

SIM14_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SIM14_DIR)
import sim14 as I14  # noqa: E402

GRID = 160
JITTER = 10.0
SEEDS = [42, 123, 256, 999]

# Combos that span the crossover at decay=0.002 plus the decay axis
COMBOS = [
    (500, 0.002),
    (1000, 0.002),
    (1500, 0.002),
    (2000, 0.002),
    (2500, 0.002),
    (1000, 0.008),
]
BIASES = [0.3, 0.5]


# --------------------------------------------------------------------------#
# Run infrastructure
# --------------------------------------------------------------------------#

def make_params_nocurve(n_termites, decay, bias):
    """No boundary (hetero, g=0), focal bias, NO curvature channel."""
    p = I14.curvature_params(0.0)
    p["grid_size"] = GRID
    p["n_termites"] = n_termites
    p["material_decay"] = decay
    p["movement_bias"] = bias
    p["home_jitter"] = JITTER
    p["jitter_mode"] = "per_step"
    # Disable curvature channel
    p["curve_follow"] = 0.0
    p["deposit_prob_gain"] = 0.0
    p["excavate_prob_gain"] = 0.0
    return p


def run_one(n, decay, bias, seed):
    """Run one no-curvature simulation and return fill + diagnostics."""
    p = make_params_nocurve(n, decay, bias)
    r = I14.run_two_region_hetero(p, seed=seed, n_seeds=2, mode="hetero")
    s = r["summary"]
    cells = s["final_n_structure_cells"]
    fill = 100.0 * cells / (GRID * GRID)
    return {
        "n": n,
        "decay": decay,
        "bias": bias,
        "seed": seed,
        "cells": cells,
        "fill_pct": round(fill, 2),
        "h7": s["crossed_h7"],
    }


# --------------------------------------------------------------------------#
# Part A: Sign reversal confirmation (#316)
# --------------------------------------------------------------------------#

def sign_reversal_test():
    """Run all combos and measure the ratio fill(0.5)/fill(0.3)."""
    t0 = time.time()
    results = []
    print("\n--- No-curvature runs (6 combos × 4 seeds × 2 biases = 48 runs) ---")
    for bias in BIASES:
        print(f"\n  bias={bias}")
        for n, decay in COMBOS:
            fills = []
            for sd in SEEDS:
                m = run_one(n, decay, bias, sd)
                fills.append(m)
                print(f"    n={n:>5} decay={decay:.4f} bias={bias} s={sd}: "
                      f"fill={m['fill_pct']:.2f}% h7={m['h7']}")
            mean_fill = np.mean([m["fill_pct"] for m in fills])
            std_fill = np.std([m["fill_pct"] for m in fills])
            print(f"    MEAN: fill={mean_fill:.2f}% ±{std_fill:.2f}")
            results.append({
                "n": n, "decay": decay, "bias": bias,
                "mean_fill": round(mean_fill, 2),
                "std_fill": round(std_fill, 2),
                "runs": fills,
            })

    # Compute ratios fill(0.5)/fill(0.3)
    fill_03 = {}
    fill_05 = {}
    for r in results:
        key = (r["n"], r["decay"])
        if r["bias"] == 0.3:
            fill_03[key] = r["mean_fill"]
        elif r["bias"] == 0.5:
            fill_05[key] = r["mean_fill"]

    print("\n--- No-curvature ratios fill(0.5)/fill(0.3) ---")
    ratios = []
    for key in sorted(fill_03.keys()):
        if key in fill_05 and fill_03[key] > 0.5:
            ratio = fill_05[key] / fill_03[key]
            ratios.append({
                "n": key[0], "decay": key[1],
                "fill_05": fill_05[key], "fill_03": fill_03[key],
                "ratio": round(ratio, 4),
            })
            sign = "↑" if ratio > 1.0 else "↓"
            print(f"  n={key[0]:>5} decay={key[1]:.4f}: "
                  f"fill_05={fill_05[key]:.2f}% fill_03={fill_03[key]:.2f}% "
                  f"ratio={ratio:.4f} {sign}")

    # Sign reversal analysis
    # At decay=0.002, find the crossover n where ratio crosses 1.0
    decay_002 = [r for r in ratios if r["decay"] == 0.002]
    decay_002.sort(key=lambda r: r["n"])
    crossover_n = None
    for i in range(len(decay_002) - 1):
        if decay_002[i]["ratio"] > 1.0 and decay_002[i + 1]["ratio"] < 1.0:
            # Linear interpolation
            r1, r2 = decay_002[i]["ratio"], decay_002[i + 1]["ratio"]
            n1, n2 = decay_002[i]["n"], decay_002[i + 1]["n"]
            crossover_n = n1 + (1.0 - r1) / (r2 - r1) * (n2 - n1)
            print(f"\n  Crossover at n≈{crossover_n:.0f} (decay=0.002)")
            break

    if not crossover_n:
        print("\n  No crossover found in decay=0.002 series")

    # Is the sign reversal robust?
    has_reversal = any(r["ratio"] > 1.0 for r in ratios) and \
                  any(r["ratio"] < 1.0 for r in ratios)
    print(f"\n  Sign reversal present: {has_reversal}")
    print(f"  Ratios > 1: {sum(1 for r in ratios if r['ratio'] > 1.0)}/{len(ratios)}")
    print(f"  Ratios < 1: {sum(1 for r in ratios if r['ratio'] < 1.0)}/{len(ratios)}")

    elapsed = time.time() - t0
    return {
        "results": results,
        "ratios": ratios,
        "crossover_n": crossover_n,
        "has_reversal": has_reversal,
        "elapsed_seconds": round(elapsed, 1),
    }


# --------------------------------------------------------------------------#
# Part B: No-curvature fill model (#318)
# --------------------------------------------------------------------------#

def fill_model_test(all_results):
    """Fit the no-curvature fill to candidate formulas."""
    # Build (n, decay, bias, fill) dataset
    data = []
    for r in all_results:
        if r["mean_fill"] < 0.3:
            continue  # skip near-zero
        data.append((r["n"], r["decay"], r["bias"], r["mean_fill"]))

    ns = np.array([d[0] for d in data], dtype=float)
    decays = np.array([d[1] for d in data], dtype=float)
    biases = np.array([d[2] for d in data], dtype=float)
    fills = np.array([d[3] for d in data], dtype=float)

    print(f"\n--- No-curvature fill model ({len(data)} data points) ---")
    print(f"  fill range: {fills.min():.2f}% — {fills.max():.2f}%")
    print(f"  n range: {ns.min():.0f} — {ns.max():.0f}")
    print(f"  decay range: {decays.min():.4f} — {decays.max():.4f}")
    print(f"  bias values: {sorted(set(biases))}")

    # Model 1: fill = C × n^α × decay^β × bias^γ
    # (same form as with-curvature power law)
    log_n = np.log(ns)
    log_decay = np.log(decays)
    log_bias = np.log(biases)
    A = np.column_stack([np.ones(len(data)), log_n, log_decay, log_bias])
    coefs, _, _, _ = np.linalg.lstsq(A, np.log(fills), rcond=None)
    C1, alpha1, beta1, gamma1 = np.exp(coefs[0]), coefs[1], coefs[2], coefs[3]
    preds1 = C1 * ns ** alpha1 * decays ** beta1 * biases ** gamma1
    ss_res1 = np.sum((fills - preds1) ** 2)
    ss_tot1 = np.sum((fills - np.mean(fills)) ** 2)
    r2_1 = 1.0 - ss_res1 / ss_tot1 if ss_tot1 > 0 else 0.0
    mae1 = np.mean(np.abs(fills - preds1))
    print(f"\n  Model 1: fill = {C1:.4f} × n^{alpha1:.4f} × decay^{beta1:.4f} "
          f"× bias^{gamma1:.4f}")
    print(f"    R² = {r2_1:.4f}, MAE = {mae1:.2f}%")

    # Model 2: fill = C × n^α × decay^β (ignore bias — is bias separable?)
    A2 = np.column_stack([np.ones(len(data)), log_n, log_decay])
    coefs2, _, _, _ = np.linalg.lstsq(A2, np.log(fills), rcond=None)
    C2, alpha2, beta2 = np.exp(coefs2[0]), coefs2[1], coefs2[2]
    preds2 = C2 * ns ** alpha2 * decays ** beta2
    ss_res2 = np.sum((fills - preds2) ** 2)
    ss_tot2 = np.sum((fills - np.mean(fills)) ** 2)
    r2_2 = 1.0 - ss_res2 / ss_tot2 if ss_tot2 > 0 else 0.0
    mae2 = np.mean(np.abs(fills - preds2))
    print(f"\n  Model 2 (no bias): fill = {C2:.4f} × n^{alpha2:.4f} × decay^{beta2:.4f}")
    print(f"    R² = {r2_2:.4f}, MAE = {mae2:.2f}%")

    # Model 3: Per-bias power law (separate fit per bias)
    print("\n  --- Per-bias power law ---")
    per_bias = {}
    for b in sorted(set(biases)):
        mask = biases == b
        if mask.sum() < 3:
            continue
        ns_b = ns[mask]
        decays_b = decays[mask]
        fills_b = fills[mask]
        A_b = np.column_stack([np.ones(mask.sum()), np.log(ns_b),
                               np.log(decays_b)])
        coefs_b, _, _, _ = np.linalg.lstsq(A_b, np.log(fills_b), rcond=None)
        C_b, alpha_b, beta_b = np.exp(coefs_b[0]), coefs_b[1], coefs_b[2]
        preds_b = C_b * ns_b ** alpha_b * decays_b ** beta_b
        ss_res_b = np.sum((fills_b - preds_b) ** 2)
        ss_tot_b = np.sum((fills_b - np.mean(fills_b)) ** 2)
        r2_b = 1.0 - ss_res_b / ss_tot_b if ss_tot_b > 0 else 0.0
        mae_b = np.mean(np.abs(fills_b - preds_b))
        per_bias[b] = {
            "C": C_b, "alpha": alpha_b, "beta": beta_b,
            "r2": r2_b, "mae": mae_b, "n_pts": int(mask.sum()),
        }
        print(f"    bias={b}: fill = {C_b:.4f} × n^{alpha_b:.4f} × "
              f"decay^{beta_b:.4f}, R²={r2_b:.4f}, MAE={mae_b:.2f}%, "
              f"n={int(mask.sum())}")

    # Model 4: Simple deposit/decay balance (no bias)
    # fill = C × n / (decay × grid²) — the naive expectation
    naive = 100.0 * ns * 0.01 / (decays * GRID * GRID)
    # Actually: fill = n_termites × deposit_base × steps / (decay × grid²)
    # At equilibrium: deposit = decay → fill = n × p_dep × (1-decay)^(-1)
    # But this is per-step deposit, not total. Let me just fit the 2-param:
    # fill = C × n / decay
    A4 = np.column_stack([np.ones(len(data)), np.log(ns) - np.log(decays)])
    coefs4, _, _, _ = np.linalg.lstsq(A4, np.log(fills), rcond=None)
    C4, delta4 = np.exp(coefs4[0]), coefs4[1]
    preds4 = C4 * (ns / decays) ** delta4
    ss_res4 = np.sum((fills - preds4) ** 2)
    ss_tot4 = np.sum((fills - np.mean(fills)) ** 2)
    r2_4 = 1.0 - ss_res4 / ss_tot4 if ss_tot4 > 0 else 0.0
    mae4 = np.mean(np.abs(fills - preds4))
    print(f"\n  Model 4 (naive n/decay): fill = {C4:.4f} × (n/decay)^{delta4:.4f}")
    print(f"    R² = {r2_4:.4f}, MAE = {mae4:.2f}%")

    # Compare to with-curvature power law (Session 122: α=0.276, β=-0.498)
    print(f"\n  --- Comparison to with-curvature power law ---")
    print(f"  With curvature (S122): α=0.276, β=-0.498, R²=0.884")
    print(f"  No curvature (Model 1): α={alpha1:.4f}, β={beta1:.4f}, "
          f"γ={gamma1:.4f}, R²={r2_1:.4f}")
    print(f"  The no-curvature n-exponent ({alpha1:.3f}) vs with-curvature "
          f"({0.276:.3f})")

    return {
        "model_1_power_law": {
            "C": C1, "alpha": alpha1, "beta": beta1, "gamma": gamma1,
            "r2": r2_1, "mae": mae1,
        },
        "model_2_no_bias": {
            "C": C2, "alpha": alpha2, "beta": beta2,
            "r2": r2_2, "mae": mae2,
        },
        "model_3_per_bias": per_bias,
        "model_4_naive": {
            "C": C4, "delta": delta4,
            "r2": r2_4, "mae": mae4,
        },
        "n_data_points": len(data),
    }


# --------------------------------------------------------------------------#
# Main
# --------------------------------------------------------------------------#

def main():
    t0 = time.time()
    print("=" * 80)
    print("NO-CURVATURE SIGN REVERSAL (#316) + FILL MODEL (#318)")
    print("=" * 80)

    # Part A: Sign reversal
    print("\n" + "=" * 80)
    print("PART A: Sign reversal confirmation (#316)")
    print("=" * 80)
    sr_result = sign_reversal_test()

    # Part B: Fill model
    print("\n" + "=" * 80)
    print("PART B: No-curvature fill model (#318)")
    print("=" * 80)
    fm_result = fill_model_test(sr_result["results"])

    # Determinism check
    print("\n--- Determinism check ---")
    r1 = run_one(500, 0.002, 0.3, 42)
    r2 = run_one(500, 0.002, 0.3, 42)
    det_ok = r1["cells"] == r2["cells"]
    print(f"  Run 1: cells={r1['cells']} fill={r1['fill_pct']:.2f}%")
    print(f"  Run 2: cells={r2['cells']} fill={r2['fill_pct']:.2f}%")
    print(f"  Deterministic: {det_ok}")

    # Save
    total_elapsed = time.time() - t0
    output = {
        "description": "No-curvature sign reversal (#316) + fill model (#318)",
        "date": "2026-12-04",
        "session": 129,
        "sign_reversal": sr_result,
        "fill_model": fm_result,
        "determinism": {
            "run1_cells": r1["cells"],
            "run2_cells": r2["cells"],
            "deterministic": det_ok,
        },
        "total_elapsed_seconds": round(total_elapsed, 1),
    }

    out_path = os.path.join(SIM14_DIR, "output", "nocurve_sign_reversal.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)
    print(f"\n\nSaved to {out_path}")
    print(f"Total elapsed: {total_elapsed:.1f}s")


if __name__ == "__main__":
    main()
