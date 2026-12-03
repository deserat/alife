"""
Cross-term model (#314) + no-curvature separability test (#315)

Session 128. Two questions:

#314: Can the (fill × bias) interaction term be added to the power law?
  Session 127 found the ratio fill(bias)/fill(0.3) is a near-perfect linear
  function of fill_03 (R²≈0.986): ratio = a_b × fill_03 + b_b.
  This means fill(bias) = a_b × fill_03² + b_b × fill_03 — a quadratic in
  fill_03 with bias-dependent coefficients. Can a_b and b_b be modeled as
  simple functions of bias? If so, the full model replaces the power law's
  separable bias^γ factor with a cross-term.

#315: Is the 77th mechanism universal or curvature-channel-specific?
  The 77th mechanism says the ratio is NOT constant (it depends on fill_03).
  Is this because the curvature channel's deposit rate is fill-dependent?
  Test: run WITHOUT curvature (curve_follow=0, deposit_prob_gain=0,
  excavate_prob_gain=0) at the same (n, decay) combos. If the ratio is
  constant (CV < 5%) without curvature, the 77th is a curvature-channel
  interaction. If it's still non-constant, it's a property of the focal
  bias itself.

METHODOLOGY:
  - No boundary (hetero, g=0) for all runs.
  - Determinism: run twice, diff.
  - #314: pure re-analysis of existing bias_modulation_sweep.json data.
  - #315: 3 (n, decay) × 4 seeds × 2 biases = 24 new no-curvature runs.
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


# --------------------------------------------------------------------------#
# Part A: Cross-term model (#314) — re-analysis of existing data
# --------------------------------------------------------------------------#

def load_existing_ratios():
    """Load ratio data from bias_modulation_sweep.json."""
    path = os.path.join(SIM14_DIR, "output", "bias_modulation_sweep.json")
    with open(path) as f:
        data = json.load(f)

    sep = data["separability"]["summary"]
    ratios_by_bias = {}
    for bias_str, info in sep.items():
        bias = float(bias_str)
        pts = []
        for r in info["ratios"]:
            pts.append({
                "n": r["n"],
                "decay": r["decay"],
                "fill_bias": r["fill_bias"],
                "fill_03": r["fill_03"],
                "ratio": r["ratio"],
            })
        ratios_by_bias[bias] = pts
    return ratios_by_bias


def fit_linear_ratio(pts):
    """Fit ratio = a × fill_03 + b. Return (a, b, r2)."""
    xs = np.array([p["fill_03"] for p in pts])
    ys = np.array([p["ratio"] for p in pts])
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


def cross_term_analysis(ratios_by_bias):
    """
    The ratio model: fill(bias) = (a_b × fill_03 + b_b) × fill_03
    = a_b × fill_03² + b_b × fill_03

    where fill_03 = C × n^α × decay^β (the bias=0.3 power law).

    Model a_b and b_b as functions of bias:
      a_b = k_a × (bias - 0.3)
      b_b = 1 + k_b × (bias - 0.3)

    If these are linear in (bias - 0.3), the full model is:
      fill(bias) = fill_03 × [1 + (bias-0.3) × (k_a × fill_03 + k_b)]

    Test: fit k_a, k_b from bias=0.5 and 0.7, predict bias=0.9.
    """
    # Fit a_b and b_b at each bias
    fits = {}
    for bias, pts in sorted(ratios_by_bias.items()):
        if len(pts) < 2:
            continue
        result = fit_linear_ratio(pts)
        if result:
            a, b, r2 = result
            fits[bias] = {"a": a, "b": b, "r2": r2, "n_pts": len(pts)}
            print(f"  bias={bias}: a={a:.6f}, b={b:.4f}, R²={r2:.4f}, "
                  f"n={len(pts)}")

    # Try linear in (bias - 0.3): a_b = k_a × d, b_b = 1 + k_b × d
    # where d = bias - 0.3
    biases_with_fits = sorted(fits.keys())
    if len(biases_with_fits) < 2:
        return {"error": "Need at least 2 bias values"}

    # Compute k_a and k_b from each pair
    print("\n  --- Linear in (bias-0.3) model ---")
    print(f"  {'bias':>6}  {'d':>6}  {'a_b':>10}  {'b_b':>8}  "
          f"{'k_a':>10}  {'k_b':>10}")
    k_a_vals = []
    k_b_vals = []
    for bias in biases_with_fits:
        d = bias - 0.3
        a_b = fits[bias]["a"]
        b_b = fits[bias]["b"]
        if abs(d) > 1e-10:
            k_a = a_b / d
            k_b = (b_b - 1.0) / d
        else:
            k_a = 0.0
            k_b = 0.0
        k_a_vals.append(k_a)
        k_b_vals.append(k_b)
        print(f"  {bias:>6.1f}  {d:>6.1f}  {a_b:>10.6f}  {b_b:>8.4f}  "
              f"{k_a:>10.6f}  {k_b:>10.6f}")

    # If k_a is constant, the model works. Check CV.
    k_a_mean = np.mean(k_a_vals)
    k_a_cv = np.std(k_a_vals) / abs(k_a_mean) if k_a_mean != 0 else 0
    k_b_mean = np.mean(k_b_vals)
    k_b_cv = np.std(k_b_vals) / abs(k_b_mean) if k_b_mean != 0 else 0
    print(f"\n  k_a: mean={k_a_mean:.6f}, CV={k_a_cv:.4f}")
    print(f"  k_b: mean={k_b_mean:.6f}, CV={k_b_cv:.4f}")

    # Also try: a_b = k_a1 × d + k_a2 × d²  (quadratic)
    # With 3 biases (0.5, 0.7, 0.9), we can fit a 2-param model.
    # a_b = k_a1 × d + k_a2 × d²
    # b_b = 1 + k_b1 × d + k_b2 × d²

    # Fit using least squares on the (d, a_b) and (d, b_b-1) data
    ds = np.array([b - 0.3 for b in biases_with_fits])
    a_bs = np.array([fits[b]["a"] for b in biases_with_fits])
    b_bs = np.array([fits[b]["b"] - 1.0 for b in biases_with_fits])

    # Quadratic fit for a_b
    if len(ds) >= 3:
        A_a = np.column_stack([ds, ds ** 2])
        k_a_quad, _, _, _ = np.linalg.lstsq(A_a, a_bs, rcond=None)
        a_pred = k_a_quad[0] * ds + k_a_quad[1] * ds ** 2
        ss_res_a = np.sum((a_bs - a_pred) ** 2)
        ss_tot_a = np.sum((a_bs - np.mean(a_bs)) ** 2)
        r2_a = 1.0 - ss_res_a / ss_tot_a if ss_tot_a > 0 else 0.0

        A_b = np.column_stack([ds, ds ** 2])
        k_b_quad, _, _, _ = np.linalg.lstsq(A_b, b_bs, rcond=None)
        b_pred = k_b_quad[0] * ds + k_b_quad[1] * ds ** 2
        ss_res_b = np.sum((b_bs - b_pred) ** 2)
        ss_tot_b = np.sum((b_bs - np.mean(b_bs)) ** 2)
        r2_b = 1.0 - ss_res_b / ss_tot_b if ss_tot_b > 0 else 0.0

        print(f"\n  --- Quadratic in (bias-0.3) ---")
        print(f"  a_b = {k_a_quad[0]:.6f} × d + {k_a_quad[1]:.6f} × d², "
              f"R²={r2_a:.4f}")
        print(f"  b_b-1 = {k_b_quad[0]:.6f} × d + {k_b_quad[1]:.6f} × d², "
              f"R²={r2_b:.4f}")

    # --- Build the full cross-term model and compute R² ---
    # Load the power-law fit for fill_03
    path_eq = os.path.join(SIM14_DIR, "output", "fill_equilibrium.json")
    with open(path_eq) as f:
        eq_data = json.load(f)

    # The power law: fill_03 = C × n^α × decay^β
    # From Session 122: C=0.2887, α=0.276, β=-0.498 (but let me re-fit from data)
    eq_pts = []
    for dp in eq_data.get("data_points", []):
        fill = dp["fill_pct"]
        if fill < 0.5 or fill >= 95.0:
            continue
        eq_pts.append((dp["n"], dp["decay"], fill))

    ns = np.array([p[0] for p in eq_pts], dtype=float)
    decays = np.array([p[1] for p in eq_pts], dtype=float)
    fills = np.array([p[2] for p in eq_pts], dtype=float)
    A = np.column_stack([np.ones(len(eq_pts)), np.log(ns), np.log(decays)])
    coefs, _, _, _ = np.linalg.lstsq(A, np.log(fills), rcond=None)
    C0, alpha0, beta0 = np.exp(coefs[0]), coefs[1], coefs[2]
    fill_03_pred = C0 * ns ** alpha0 * decays ** beta0
    ss_res_03 = np.sum((fills - fill_03_pred) ** 2)
    ss_tot_03 = np.sum((fills - np.mean(fills)) ** 2)
    r2_03 = 1.0 - ss_res_03 / ss_tot_03
    print(f"\n  --- Bias=0.3 power law ---")
    print(f"  fill_03 = {C0:.4f} × n^{alpha0:.4f} × decay^{beta0:.4f}, "
          f"R²={r2_03:.4f}, n={len(eq_pts)}")

    # Now build the cross-term model:
    # fill(bias) = [a_b(bias) × fill_03 + b_b(bias)] × fill_03
    # Using the linear-in-d model: a_b = k_a × d, b_b = 1 + k_b × d
    # (Use mean k_a and k_b from the linear check)
    # And the quadratic model if available.

    # Load ALL data points with their (n, decay, bias, fill)
    path_bm = os.path.join(SIM14_DIR, "output", "bias_modulation_sweep.json")
    with open(path_bm) as f:
        bm_data = json.load(f)

    # Build combined dataset: (bias, n, decay) -> mean_fill
    all_fills = {}
    for dp in eq_data.get("data_points", []):
        fill = dp["fill_pct"]
        if fill < 0.5 or fill >= 95.0:
            continue
        key = (0.3, dp["n"], dp["decay"])
        if key not in all_fills:
            all_fills[key] = fill

    # focal_bias_ceiling_sweep data
    fb_path = os.path.join(SIM14_DIR, "output", "focal_bias_ceiling_sweep.json")
    if os.path.exists(fb_path):
        with open(fb_path) as f:
            fb = json.load(f)
        for k, v in fb.items():
            if not k.startswith("bias_"):
                continue
            for nk, nv in v.items():
                if isinstance(nv, dict) and "mean_fill" in nv:
                    bias = nv["movement_bias"]
                    n = nv["n_termites"]
                    decay = 0.002
                    key = (bias, n, decay)
                    if key not in all_fills:
                        all_fills[key] = nv["mean_fill"]

    # New data from bias_modulation_sweep
    for nd in bm_data.get("new_data", []):
        key = (nd["bias"], nd["n"], nd["decay"])
        all_fills[key] = nd["mean_fill"]

    # Cross-term model predictions
    # Model 1: Linear cross-term
    #   fill(bias) = fill_03 × [1 + k_a_mean × (bias-0.3) × fill_03
    #                            + k_b_mean × (bias-0.3)]
    #   = fill_03 × [1 + (bias-0.3) × (k_a_mean × fill_03 + k_b_mean)]
    cross_preds_1 = []
    cross_actuals_1 = []
    for (bias, n, decay), fill in all_fills.items():
        if bias == 0.3:
            continue  # trivially ratio=1
        f03 = C0 * n ** alpha0 * decay ** beta0
        d = bias - 0.3
        ratio_pred = 1.0 + d * (k_a_mean * f03 + k_b_mean)
        fill_pred = ratio_pred * f03
        cross_preds_1.append(fill_pred)
        cross_actuals_1.append(fill)

    cross_preds_1 = np.array(cross_preds_1)
    cross_actuals_1 = np.array(cross_actuals_1)
    ss_res_ct = np.sum((cross_actuals_1 - cross_preds_1) ** 2)
    ss_tot_ct = np.sum((cross_actuals_1 - np.mean(cross_actuals_1)) ** 2)
    r2_ct1 = 1.0 - ss_res_ct / ss_tot_ct if ss_tot_ct > 0 else 0.0
    mae_ct1 = np.mean(np.abs(cross_actuals_1 - cross_preds_1))
    print(f"\n  --- Cross-term model 1 (linear in d) ---")
    print(f"  fill = fill_03 × [1 + (bias-0.3) × ({k_a_mean:.6f} × fill_03 "
          f"+ {k_b_mean:.6f})]")
    print(f"  R² = {r2_ct1:.4f}, MAE = {mae_ct1:.2f}%, n = {len(cross_actuals_1)}")

    # Model 2: Quadratic cross-term (if available)
    if len(ds) >= 3:
        cross_preds_2 = []
        cross_actuals_2 = []
        for (bias, n, decay), fill in all_fills.items():
            if bias == 0.3:
                continue
            f03 = C0 * n ** alpha0 * decay ** beta0
            d = bias - 0.3
            a_b_pred = k_a_quad[0] * d + k_a_quad[1] * d ** 2
            b_b_pred = 1.0 + k_b_quad[0] * d + k_b_quad[1] * d ** 2
            ratio_pred = a_b_pred * f03 + b_b_pred
            fill_pred = ratio_pred * f03
            cross_preds_2.append(fill_pred)
            cross_actuals_2.append(fill)

        cross_preds_2 = np.array(cross_preds_2)
        cross_actuals_2 = np.array(cross_actuals_2)
        ss_res_ct2 = np.sum((cross_actuals_2 - cross_preds_2) ** 2)
        ss_tot_ct2 = np.sum((cross_actuals_2 - np.mean(cross_actuals_2)) ** 2)
        r2_ct2 = 1.0 - ss_res_ct2 / ss_tot_ct2 if ss_tot_ct2 > 0 else 0.0
        mae_ct2 = np.mean(np.abs(cross_actuals_2 - cross_preds_2))
        print(f"\n  --- Cross-term model 2 (quadratic in d) ---")
        print(f"  R² = {r2_ct2:.4f}, MAE = {mae_ct2:.2f}%, "
              f"n = {len(cross_actuals_2)}")

    # Compare to the 3-param power law R² (0.864)
    print(f"\n  --- Comparison ---")
    print(f"  3-param power law (separable bias): R² = 0.8639")
    print(f"  Cross-term model 1 (linear):       R² = {r2_ct1:.4f}")
    if len(ds) >= 3:
        print(f"  Cross-term model 2 (quadratic):    R² = {r2_ct2:.4f}")

    return {
        "per_bias_fits": fits,
        "k_a_mean": k_a_mean,
        "k_a_cv": k_a_cv,
        "k_b_mean": k_b_mean,
        "k_b_cv": k_b_cv,
        "r2_linear_cross": r2_ct1,
        "mae_linear_cross": mae_ct1,
        "r2_quadratic_cross": r2_ct2 if len(ds) >= 3 else None,
        "mae_quadratic_cross": mae_ct2 if len(ds) >= 3 else None,
        "fill_03_power_law": {
            "C": C0, "alpha": alpha0, "beta": beta0, "r2": r2_03,
            "n_points": len(eq_pts),
        },
    }


# --------------------------------------------------------------------------#
# Part B: No-curvature separability test (#315)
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


def run_one_nocurve(n, decay, bias, seed):
    """Run one no-curvature simulation and return fill_pct."""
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


def nocurve_test():
    """Run no-curvature condition and test separability."""
    # 3 (n, decay) combos × 4 seeds × 2 biases = 24 runs
    combos = [
        (1000, 0.002),
        (1000, 0.008),
        (2500, 0.002),
    ]
    biases = [0.3, 0.5]

    t0 = time.time()
    results = []
    print("\n--- No-curvature runs ---")
    for bias in biases:
        print(f"\n  bias={bias}")
        for n, decay in combos:
            fills = []
            for sd in SEEDS:
                m = run_one_nocurve(n, decay, bias, sd)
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

    # Compute ratios fill(0.5)/fill(0.3) without curvature
    fill_03 = {}
    fill_05 = {}
    for r in results:
        key = (r["n"], r["decay"])
        if r["bias"] == 0.3:
            fill_03[key] = r["mean_fill"]
        elif r["bias"] == 0.5:
            fill_05[key] = r["mean_fill"]

    print("\n--- No-curvature ratios fill(0.5)/fill(0.3) ---")
    nocurve_ratios = []
    for key in sorted(fill_03.keys()):
        if key in fill_05 and fill_03[key] > 0.5:
            ratio = fill_05[key] / fill_03[key]
            nocurve_ratios.append({
                "n": key[0], "decay": key[1],
                "fill_bias": fill_05[key], "fill_03": fill_03[key],
                "ratio": round(ratio, 4),
            })
            print(f"  n={key[0]:>5} decay={key[1]:.4f}: "
                  f"fill_05={fill_05[key]:.2f}% fill_03={fill_03[key]:.2f}% "
                  f"ratio={ratio:.4f}")

    if nocurve_ratios:
        ratio_vals = [r["ratio"] for r in nocurve_ratios]
        mean_r = np.mean(ratio_vals)
        std_r = np.std(ratio_vals)
        cv = std_r / mean_r if mean_r > 0 else 0
        print(f"\n  No-curvature: mean ratio={mean_r:.4f}, "
              f"std={std_r:.4f}, CV={cv:.4f}")
        print(f"  Separable (CV < 5%): {cv < 0.05}")

    # Compare to with-curvature ratios
    print("\n--- With-curvature ratios (from existing data) ---")
    with_path = os.path.join(SIM14_DIR, "output", "bias_modulation_sweep.json")
    with open(with_path) as f:
        with_data = json.load(f)
    with_ratios_05 = with_data["separability"]["summary"]["0.5"]["ratios"]
    # Filter to the same 3 combos
    combo_keys = set((c[0], c[1]) for c in combos)
    with_filtered = [r for r in with_ratios_05
                     if (r["n"], r["decay"]) in combo_keys]
    for r in with_filtered:
        print(f"  n={r['n']:>5} decay={r['decay']:.4f}: "
              f"fill_05={r['fill_bias']:.2f}% fill_03={r['fill_03']:.2f}% "
              f"ratio={r['ratio']:.4f}")
    with_ratio_vals = [r["ratio"] for r in with_filtered]
    with_mean = np.mean(with_ratio_vals)
    with_std = np.std(with_ratio_vals)
    with_cv = with_std / with_mean if with_mean > 0 else 0
    print(f"\n  With-curvature: mean ratio={with_mean:.4f}, "
          f"std={with_std:.4f}, CV={with_cv:.4f}")

    print(f"\n--- Comparison ---")
    print(f"  With curvature:    CV = {with_cv:.4f} "
          f"({'separable' if with_cv < 0.05 else 'NOT separable'})")
    if nocurve_ratios:
        print(f"  Without curvature: CV = {cv:.4f} "
              f"({'separable' if cv < 0.05 else 'NOT separable'})")
        print(f"\n  77th mechanism is "
              f"{'curvature-channel-specific' if cv < 0.05 and with_cv >= 0.05 else 'NOT curvature-channel-specific (persists without curvature)'}")

    elapsed = time.time() - t0

    # Determinism check
    print("\n--- Determinism check ---")
    r1 = run_one_nocurve(1000, 0.002, 0.3, 42)
    r2 = run_one_nocurve(1000, 0.002, 0.3, 42)
    det_ok = r1["cells"] == r2["cells"]
    print(f"  Run 1: cells={r1['cells']} fill={r1['fill_pct']:.2f}%")
    print(f"  Run 2: cells={r2['cells']} fill={r2['fill_pct']:.2f}%")
    print(f"  Deterministic: {det_ok}")

    return {
        "results": results,
        "nocurve_ratios": nocurve_ratios,
        "nocurve_cv": cv if nocurve_ratios else None,
        "nocurve_mean_ratio": mean_r if nocurve_ratios else None,
        "with_curvature_cv": with_cv,
        "with_curvature_mean_ratio": with_mean,
        "determinism": {
            "run1_cells": r1["cells"],
            "run2_cells": r2["cells"],
            "deterministic": det_ok,
        },
        "elapsed_seconds": round(elapsed, 1),
    }


# --------------------------------------------------------------------------#
# Main
# --------------------------------------------------------------------------#

def main():
    t0 = time.time()
    print("=" * 80)
    print("INTERACTION TERM (#314) + NO-CURVATURE SEPARABILITY (#315)")
    print("=" * 80)

    # Part A: Cross-term model
    print("\n" + "=" * 80)
    print("PART A: Cross-term model (#314)")
    print("=" * 80)
    ratios_by_bias = load_existing_ratios()
    print(f"\n  Loaded ratios for biases: {sorted(ratios_by_bias.keys())}")
    for bias, pts in sorted(ratios_by_bias.items()):
        print(f"    bias={bias}: {len(pts)} points")
    ct_result = cross_term_analysis(ratios_by_bias)

    # Part B: No-curvature test
    print("\n" + "=" * 80)
    print("PART B: No-curvature separability test (#315)")
    print("=" * 80)
    nc_result = nocurve_test()

    # Save
    total_elapsed = time.time() - t0
    output = {
        "description": "Cross-term model (#314) + no-curvature test (#315)",
        "date": "2026-12-03",
        "session": 128,
        "cross_term": ct_result,
        "no_curvature": nc_result,
        "total_elapsed_seconds": round(total_elapsed, 1),
    }

    out_path = os.path.join(SIM14_DIR, "output", "interaction_nocurve.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)
    print(f"\n\nSaved to {out_path}")
    print(f"Total elapsed: {total_elapsed:.1f}s")


if __name__ == "__main__":
    main()
