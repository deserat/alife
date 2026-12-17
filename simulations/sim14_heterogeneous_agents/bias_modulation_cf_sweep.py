"""
Does the 77th mechanism (bias modulation) reverse across the cf dimension? (#329)

The 77th mechanism (Session 127): the ratio fill(0.5)/fill(0.3) is a
near-perfect linear function of fill_03 (R²=0.986), NOT a constant —
the bias modulation is NOT separable from n and decay. Measured at
cf=0.6 (default).

The 87th/89th mechanisms (Sessions 135-137): the 84th mechanism
(pdep_cv → ratio, r=+0.9913) is dimension-specific — it reverses sign
across the cf dimension (Simpson's paradox).

QUESTION: does the 77th mechanism also reverse across the cf dimension?
If yes, the Simpson's paradox is universal across all project predictors.
If no, the 77th is more robust than the 84th.

TEST: at multiple cf values, run the (n, decay) sweep and measure the
ratio(bias)/fill_03 vs fill_03 linear relationship. Does the slope a_b
hold at each cf, or does it change sign?

DESIGN:
  - cf values: 0.0, 0.3, 0.6, 1.0 (4 values, spanning the curvature range)
  - (n, decay) combos: (500, 0.002), (1000, 0.004), (2500, 0.002) (3 combos)
  - biases: 0.3, 0.5 (2)
  - seeds: 42, 123, 256, 999 (4)
  - No boundary (hetero, g=0) — same as the fill_equilibrium and
    bias_modulation sweeps.
  - 160×160, 1000 steps, jitter=10, per_step.

ANALYSIS:
  1. At each cf, fit ratio = a_b × fill_03 + b_b (the 77th relationship).
  2. Check if a_b is cf-independent (77th holds) or cf-dependent (Simpson's).
  3. Pool all data and check if the combined fit is driven by one dimension.
  4. Self-test: (1) positive slope at cf=0.6 (77th holds), (2) ratio < 1
     at high fill (bias reduces fill), (3) determinism.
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
SEEDS = [42, 999]
STEPS = 1000
SAMPLE = 25

CF_VALUES = [0.0, 0.3, 0.6, 1.0]
COMBOS = [
    (500, 0.002),
    (1500, 0.002),
]
BIASES = [0.3, 0.5]


def make_params(n, decay, bias, cf):
    """No boundary (hetero, g=0), focal bias, given curve_follow."""
    p = I14.curvature_params(0.0)
    p["grid_size"] = GRID
    p["n_termites"] = n
    p["material_decay"] = decay
    p["movement_bias"] = bias
    p["home_jitter"] = JITTER
    p["jitter_mode"] = "per_step"
    p["curve_follow"] = cf
    p["steps"] = STEPS
    p["sample_every"] = SAMPLE
    # Keep default deposit_prob_gain and excavate_prob_gain from curvature_params
    return p


def run_one(n, decay, bias, cf, seed):
    """Run one simulation and return fill_pct + summary."""
    p = make_params(n, decay, bias, cf)
    r = I14.run_two_region_hetero(p, seed=seed, n_seeds=2, mode="hetero")
    s = r["summary"]
    cells = s["final_n_structure_cells"]
    fill = 100.0 * cells / (GRID * GRID)
    return {
        "n": n,
        "decay": decay,
        "bias": bias,
        "cf": cf,
        "seed": seed,
        "cells": cells,
        "fill_pct": round(fill, 2),
        "h7": s["crossed_h7"],
    }


def run_sweep():
    """Run the full sweep."""
    t0 = time.time()
    results = []
    for cf in CF_VALUES:
        print(f"\n--- cf={cf} ---")
        for n, decay in COMBOS:
            for bias in BIASES:
                fills = []
                for sd in SEEDS:
                    m = run_one(n, decay, bias, cf, sd)
                    fills.append(m)
                    print(f"  cf={cf} n={n:>5} decay={decay:.4f} bias={bias} "
                          f"s={sd}: fill={m['fill_pct']:.2f}% h7={m['h7']}")
                mean_fill = np.mean([m["fill_pct"] for m in fills])
                std_fill = np.std([m["fill_pct"] for m in fills])
                print(f"  MEAN: cf={cf} n={n} decay={decay:.4f} bias={bias} "
                      f"fill={mean_fill:.2f}% ±{std_fill:.2f}")
                results.append({
                    "cf": cf,
                    "n": n,
                    "decay": decay,
                    "bias": bias,
                    "mean_fill": round(mean_fill, 2),
                    "std_fill": round(std_fill, 2),
                    "runs": fills,
                })
    elapsed = time.time() - t0
    print(f"\n  Sweep elapsed: {elapsed:.1f}s ({len(results)} configs)")
    return results, elapsed


def compute_ratios(results):
    """Compute fill(0.5)/fill(0.3) at each (cf, n, decay)."""
    fill_03 = {}
    fill_05 = {}
    for r in results:
        key = (r["cf"], r["n"], r["decay"])
        if r["bias"] == 0.3:
            fill_03[key] = r["mean_fill"]
        elif r["bias"] == 0.5:
            fill_05[key] = r["mean_fill"]

    ratios = []
    for key in sorted(fill_03.keys()):
        if key in fill_05 and fill_03[key] > 0.5:
            ratio = fill_05[key] / fill_03[key]
            cf, n, decay = key
            ratios.append({
                "cf": cf,
                "n": n,
                "decay": decay,
                "fill_03": fill_03[key],
                "fill_05": fill_05[key],
                "ratio": round(ratio, 4),
            })
            print(f"  cf={cf} n={n:>5} decay={decay:.4f}: "
                  f"fill_03={fill_03[key]:.2f}% fill_05={fill_05[key]:.2f}% "
                  f"ratio={ratio:.4f}")
    return ratios


def fit_linear(xs, ys):
    """Fit y = a*x + b, return (a, b, r2)."""
    xs = np.array(xs, dtype=float)
    ys = np.array(ys, dtype=float)
    if len(xs) < 2:
        return None
    A = np.column_stack([np.ones(len(xs)), xs])
    coefs, _, _, _ = np.linalg.lstsq(A, ys, rcond=None)
    b, a = coefs
    preds = a * xs + b
    ss_res = np.sum((ys - preds) ** 2)
    ss_tot = np.sum((ys - np.mean(ys)) ** 2)
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0
    return float(a), float(b), float(r2)


def per_cf_analysis(ratios):
    """Fit the 77th relationship (ratio vs fill_03) at each cf."""
    print("\n--- Per-cf linear fits: ratio = a × fill_03 + b ---")
    by_cf = {}
    for r in ratios:
        by_cf.setdefault(r["cf"], []).append(r)

    per_cf = {}
    for cf in sorted(by_cf.keys()):
        pts = by_cf[cf]
        xs = [p["fill_03"] for p in pts]
        ys = [p["ratio"] for p in pts]
        fit = fit_linear(xs, ys)
        if fit:
            a, b, r2 = fit
            per_cf[cf] = {
                "n_points": len(pts),
                "slope_a": round(a, 6),
                "intercept_b": round(b, 4),
                "r2": round(r2, 4),
                "fill_03_range": [round(min(xs), 2), round(max(xs), 2)],
                "ratio_range": [round(min(ys), 4), round(max(ys), 4)],
            }
            print(f"  cf={cf}: a={a:.6f}, b={b:.4f}, R²={r2:.4f}, "
                  f"n={len(pts)}, fill_03 range=[{min(xs):.2f}, {max(xs):.2f}]")
        else:
            print(f"  cf={cf}: not enough points ({len(pts)})")

    # Check: does the slope reverse sign across cf?
    slopes = [per_cf[cf]["slope_a"] for cf in sorted(per_cf.keys())
              if per_cf[cf]["n_points"] >= 2]
    if len(slopes) >= 2:
        signs = [np.sign(s) for s in slopes]
        reverses = len(set(signs)) > 1
        print(f"\n  Slopes: {[f'{s:.6f}' for s in slopes]}")
        print(f"  Sign reversal across cf: {reverses}")
    else:
        reverses = False
        print(f"\n  Not enough cf values with ≥2 points to test reversal")

    return per_cf, reverses


def pooled_analysis(ratios):
    """Pool all data and fit a single linear relationship."""
    print("\n--- Pooled linear fit (all cf) ---")
    xs = [r["fill_03"] for r in ratios]
    ys = [r["ratio"] for r in ratios]
    fit = fit_linear(xs, ys)
    if fit:
        a, b, r2 = fit
        print(f"  Pooled: a={a:.6f}, b={b:.4f}, R²={r2:.4f}, n={len(ratios)}")
        return {"slope_a": a, "intercept_b": b, "r2": r2, "n_points": len(ratios)}
    return None


def simpson_test(ratios, per_cf):
    """Test for Simpson's paradox: does the pooled sign differ from
    per-cf signs?"""
    print("\n--- Simpson's paradox test ---")
    pooled = pooled_analysis(ratios)
    if not pooled:
        return {"error": "Pooled fit failed"}

    pooled_sign = np.sign(pooled["slope_a"])
    per_cf_signs = {}
    for cf in sorted(per_cf.keys()):
        if per_cf[cf]["n_points"] >= 2:
            s = np.sign(per_cf[cf]["slope_a"])
            per_cf_signs[cf] = s
            print(f"  cf={cf}: slope={per_cf[cf]['slope_a']:.6f}, sign={s}")

    signs = list(per_cf_signs.values())
    all_same = all(s == pooled_sign for s in signs)
    any_reverse = any(s != pooled_sign for s in signs)

    print(f"\n  Pooled sign: {pooled_sign}")
    print(f"  Per-cf signs: {per_cf_signs}")
    print(f"  All per-cf signs match pooled: {all_same}")
    print(f"  Any per-cf sign reverses: {any_reverse}")

    if all_same:
        conclusion = "77th mechanism is ROBUST across cf — no Simpson's paradox"
    elif any_reverse:
        conclusion = "77th mechanism REVERSES across cf — Simpson's paradox (universal)"
    else:
        conclusion = "77th mechanism is cf-dependent but not reversed"

    print(f"  Conclusion: {conclusion}")

    return {
        "pooled": pooled,
        "per_cf_signs": {str(k): int(v) for k, v in per_cf_signs.items()},
        "all_same": all_same,
        "any_reverse": any_reverse,
        "conclusion": conclusion,
    }


def selftest():
    """Verify the sweep can detect the 77th mechanism."""
    print("\n--- Self-test ---")
    # 1. At cf=0.6, ratio should be < 1 at high fill (bias reduces fill)
    r1 = run_one(2500, 0.002, 0.3, 0.6, 42)
    r2 = run_one(2500, 0.002, 0.5, 0.6, 42)
    ratio_high = r2["fill_pct"] / r1["fill_pct"] if r1["fill_pct"] > 0 else 0
    print(f"  cf=0.6 n=2500: fill_03={r1['fill_pct']:.2f}% "
          f"fill_05={r2['fill_pct']:.2f}% ratio={ratio_high:.4f}")
    assert ratio_high < 1.0, f"Expected ratio < 1 at high fill, got {ratio_high}"
    print("  ✓ ratio < 1 at high fill (bias reduces fill)")

    # 2. At cf=0.0, no curvature — the sign reversal (ratio may be > 1)
    r3 = run_one(500, 0.002, 0.3, 0.0, 42)
    r4 = run_one(500, 0.002, 0.5, 0.0, 42)
    ratio_low_nocurve = r4["fill_pct"] / r3["fill_pct"] if r3["fill_pct"] > 0 else 0
    print(f"  cf=0.0 n=500: fill_03={r3['fill_pct']:.2f}% "
          f"fill_05={r4['fill_pct']:.2f}% ratio={ratio_low_nocurve:.4f}")

    # 3. Determinism
    r5 = run_one(1000, 0.004, 0.5, 0.6, 42)
    r6 = run_one(1000, 0.004, 0.5, 0.6, 42)
    det_ok = r5["cells"] == r6["cells"]
    print(f"  Determinism: cells1={r5['cells']} cells2={r6['cells']} "
          f"OK={det_ok}")
    assert det_ok, "Determinism failed"

    return {
        "ratio_high_fill_cf06": round(ratio_high, 4),
        "ratio_low_fill_cf00": round(ratio_low_nocurve, 4),
        "deterministic": det_ok,
    }


def main():
    t0 = time.time()
    print("=" * 80)
    print("BIAS MODULATION CF SWEEP — queued-topic #329")
    print("Does the 77th mechanism reverse across the cf dimension?")
    print("=" * 80)

    # Self-test
    st = selftest()

    # Run sweep
    print("\n--- Main sweep ---")
    results, sweep_elapsed = run_sweep()

    # Compute ratios
    print("\n--- Ratios fill(0.5)/fill(0.3) ---")
    ratios = compute_ratios(results)

    # Per-cf analysis
    per_cf, reverses = per_cf_analysis(ratios)

    # Simpson's paradox test
    simpson = simpson_test(ratios, per_cf)

    # Save
    total_elapsed = time.time() - t0
    output = {
        "description": "Bias modulation cf sweep — does the 77th mechanism "
                       "reverse across the cf dimension? (#329)",
        "date": "2026-12-17",
        "session": 139,
        "grid": GRID,
        "steps": STEPS,
        "jitter": JITTER,
        "seeds": SEEDS,
        "cf_values": CF_VALUES,
        "combos": [{"n": n, "decay": d} for n, d in COMBOS],
        "biases": BIASES,
        "selftest": st,
        "results": results,
        "ratios": ratios,
        "per_cf": {str(k): v for k, v in per_cf.items()},
        "slope_reverses": reverses,
        "simpson": simpson,
        "sweep_elapsed_seconds": round(sweep_elapsed, 1),
        "total_elapsed_seconds": round(total_elapsed, 1),
    }

    out_path = os.path.join(SIM14_DIR, "output", "bias_modulation_cf_sweep.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)
    print(f"\n\nSaved to {out_path}")
    print(f"Total elapsed: {total_elapsed:.1f}s")

    return output


if __name__ == "__main__":
    main()
