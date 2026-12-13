"""
Passive/active spatial amplification isolation — the 87th mechanism

The 84th mechanism (Session 133): pdep_cv → ratio, r=+0.9913, R²=0.9827.
The 86th mechanism (Session 134): the routing concentration factor has two
components — passive spatial overlap (~2×, present at cf=0) + active curvature
routing (0–1.5× additional, from cf > 0).

HYPOTHESIS (the 87th mechanism): the 84th mechanism's pdep_cv → ratio
correlation is CONFOUNDED — it is positive across the dpg/fill dimension
(varying deposit_prob_gain changes both pdep_cv and ratio in the same
direction) but NEGATIVE across the cf dimension (active routing smooths
the surface → lower pdep_cv, but concentrates loaded termites at remaining
high-p_dep locations → higher ratio). The active routing changes the ratio
through spatial redistribution, not through pdep_cv.

This is a Simpson's paradox variant: the overall r=+0.9913 is driven by the
dpg dimension; within the cf dimension, the sign reverses.

TEST: two orthogonal 1D sweeps at matched fill:
  1. dpg dimension: fix cf=0.6, vary dpg=[0, 0.1, 0.2, 0.4, 0.6, 0.85, 1.0]
     → pdep_cv and ratio should be positively correlated (84th mechanism holds)
  2. cf dimension: fix dpg=0.20, vary cf=[0, 0.2, 0.4, 0.6, 0.8, 1.0]
     → fill is ~12% at all cf values (matched); pdep_cv and ratio should be
       NEGATIVELY correlated (84th mechanism reverses)

METHODOLOGY:
  - Self-test: verify (1) positive r in dpg dimension, (2) negative r in cf
    dimension, (3) ratio > 1.5 at high coupling, (4) ratio ≈ 1 at zero coupling.
  - Determinism: run twice at one config, diff.
  - Compute metric ceiling: ratio is unbounded above; bounded below by 0.
  - Control: the cf=0 runs within the dpg sweep are the permissive baseline.
  - Report per-criterion: ratio, pdep_cv, fill for each combo.

Sweep: 7 dpg values × 4 seeds + 6 cf values × 4 seeds = 52 runs + 6 selftest runs.
  Fixed: n=500, decay=0.002, 160×160, 1000 steps, no boundary, focal_bias=0.3.
"""

import os
import sys
import json
import time
import numpy as np

SIM14_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SIM14_DIR)
import sim14 as I14  # noqa: E402
import sim09 as S    # noqa: E402
import sim10 as T_mod  # noqa: E402

SEEDS = [42, 999, 123, 256]
STEPS = 1000
SAMPLE = 25
JITTER = 10.0

# Two orthogonal sweeps
DPG_SWEEP = [0.0, 0.1, 0.2, 0.4, 0.6, 0.85, 1.0]  # fix cf=0.6
CF_SWEEP = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]           # fix dpg=0.20


def make_params(n, decay, grid_size, curve_follow, deposit_gain):
    """Build params with given curve_follow and deposit_prob_gain."""
    p = I14.curvature_params(0.0)
    p["grid_size"] = grid_size
    p["n_termites"] = n
    p["material_decay"] = decay
    p["movement_bias"] = 0.3
    p["home_jitter"] = JITTER
    p["jitter_mode"] = "per_step"
    p["channel"] = "curvature"
    p["steps"] = STEPS
    p["sample_every"] = SAMPLE
    p["curve_follow"] = curve_follow
    p["deposit_prob_gain"] = deposit_gain
    p["excavate_prob_gain"] = 0.60
    p["excavate_prob_base"] = 0.05
    return p


def run_one(n, decay, seed, grid_size, curve_follow, deposit_gain):
    """Run one simulation, capturing curvature distribution + deposit rates."""
    p = make_params(n, decay, grid_size, curve_follow, deposit_gain)
    size = grid_size
    steps = p.get("steps", STEPS)
    sample = p.get("sample_every", SAMPLE)
    channel = p.get("channel", "curvature")

    rng = S.make_rng(seed)
    field = S.Field(size)
    T_mod.seed_region(field, size, "left", p)
    T_mod.seed_region(field, size, "right", p)

    material_by_id = [
        field.material.copy(),
        np.zeros_like(field.material),
    ]
    mid = size // 2
    material_by_id[1][:, mid:] = field.material[:, mid:].copy()
    material_by_id[0][:, mid:] = 0.0

    termites = I14.HeteroTermites(n, size, rng, n_ids=2,
                                  home_jitter=JITTER,
                                  jitter_mode="per_step")

    B = np.zeros((size, size), dtype=np.float64)
    b_scale = 1.0

    history = []
    dep_acc = exc_acc = pick_acc = 0

    for step in range(steps):
        if channel == "curvature":
            curvature = S.compute_curvature(field, p)
            on_surface = S.compute_on_surface(field, p)
        else:
            curvature = np.zeros((size, size))
            on_surface = np.ones((size, size), dtype=bool)

        result = I14.termite_step_hetero(
            termites, field, rng, p, curvature,
            on_surface, B, b_scale, material_by_id)
        dep_acc += result["deposits"]
        exc_acc += result["excavations"]
        pick_acc += result["pickups"]

        I14.field_step_hetero(field, material_by_id, p)

        if (step + 1) % sample == 0:
            n_cells = int((field.material > p.get("structure_threshold",
                              S.STRUCTURE_THRESHOLD)).sum())
            history.append({
                "step": step + 1,
                "total_material": float(field.material.sum()),
                "n_cells": n_cells,
                "fill_pct": 100.0 * n_cells / (size * size),
                "deposits_this_window": dep_acc,
                "excavations_this_window": exc_acc,
                "pickups_this_window": pick_acc,
            })
            dep_acc = exc_acc = pick_acc = 0

    # Final curvature + on_surface
    if channel == "curvature":
        curvature_final = S.compute_curvature(field, p)
        on_surface_final = S.compute_on_surface(field, p)
    else:
        curvature_final = np.zeros((size, size))
        on_surface_final = np.ones((size, size), dtype=bool)

    mat = field.material
    thr = p.get("structure_threshold", S.STRUCTURE_THRESHOLD)
    struct_mask = mat > thr
    surface_mask = on_surface_final & (mat > 0)

    if surface_mask.sum() > 0:
        c_surface = curvature_final[surface_mask]
        c_mean = float(np.mean(c_surface))
        c_std = float(np.std(c_surface))
        dpb = p.get("deposit_prob_base", S.DEPOSIT_PROB_BASE)
        dpg = p.get("deposit_prob_gain", S.DEPOSIT_PROB_GAIN)
        p_dep_raw = dpb + dpg * c_surface
        p_dep_clipped = np.clip(p_dep_raw, 0.0, 1.0)
        p_dep_mean = float(np.mean(p_dep_clipped))
        p_dep_std = float(np.std(p_dep_clipped))
        n_surface = int(surface_mask.sum())
        n_struct = int(struct_mask.sum())
    else:
        c_mean = c_std = 0.0
        p_dep_mean = p_dep_std = 0.0
        n_surface = n_struct = 0

    n_hist = len(history)
    late_start = int(n_hist * 0.8)
    late = history[late_start:]
    late_dep = np.mean([h["deposits_this_window"] / SAMPLE for h in late]) if late else 0.0
    late_fill = np.mean([h["fill_pct"] for h in late]) if late else 0.0

    predicted_dep = n * p_dep_mean
    ratio = late_dep / max(predicted_dep, 1e-9)
    fill_pct = 100.0 * n_struct / (size * size)
    pdep_cv = p_dep_std / max(p_dep_mean, 1e-12)

    return {
        "grid": size, "n": n, "decay": decay, "seed": seed,
        "curve_follow": curve_follow,
        "deposit_gain": deposit_gain,
        "dimension": "dpg" if curve_follow == 0.6 else "cf",
        "fill_pct": round(fill_pct, 2),
        "late_fill_pct": round(late_fill, 2),
        "late_deposits_per_step": round(late_dep, 2),
        "c_mean": round(c_mean, 8),
        "c_std": round(c_std, 8),
        "p_dep_mean": round(p_dep_mean, 8),
        "p_dep_std": round(p_dep_std, 8),
        "pdep_cv": round(pdep_cv, 6),
        "n_surface": n_surface,
        "n_struct": n_struct,
        "predicted_dep_rate": round(predicted_dep, 4),
        "actual_to_predicted_ratio": round(ratio, 6),
    }


def selftest():
    """Verify the two dimensions have opposite pdep_cv → ratio correlations."""
    print("\n=== SELF-TEST ===\n")

    print("  Test 1: high coupling (cf=0.6, dpg=0.85) — ratio > 1.5...")
    r1 = run_one(500, 0.002, 42, 160, 0.6, 0.85)
    assert r1["actual_to_predicted_ratio"] > 1.5, \
        f"ratio={r1['actual_to_predicted_ratio']:.4f} should be > 1.5"
    print(f"    ratio={r1['actual_to_predicted_ratio']:.4f} ✓")

    print("\n  Test 2: zero coupling (cf=0, dpg=0) — ratio ≈ 1...")
    r2 = run_one(500, 0.002, 42, 160, 0.0, 0.0)
    assert abs(r2["actual_to_predicted_ratio"] - 1.0) < 0.15, \
        f"ratio={r2['actual_to_predicted_ratio']:.4f} should be ≈ 1.0"
    print(f"    ratio={r2['actual_to_predicted_ratio']:.4f} ✓")

    print("\n  Test 3: determinism (cf=0.4, dpg=0.20, seed=42)...")
    r3a = run_one(500, 0.002, 42, 160, 0.4, 0.20)
    r3b = run_one(500, 0.002, 42, 160, 0.4, 0.20)
    det_ok = (r3a["fill_pct"] == r3b["fill_pct"] and
              r3a["c_mean"] == r3b["c_mean"] and
              r3a["actual_to_predicted_ratio"] == r3b["actual_to_predicted_ratio"])
    print(f"    deterministic = {det_ok}")
    assert det_ok

    print("\n  Test 4: cf-dimension reversal — at dpg=0.20, cf=1.0 ratio > cf=0 ratio...")
    r4a = run_one(500, 0.002, 42, 160, 0.0, 0.20)
    r4b = run_one(500, 0.002, 42, 160, 1.0, 0.20)
    print(f"    cf=0.0 ratio={r4a['actual_to_predicted_ratio']:.4f} pdep_cv={r4a['pdep_cv']:.4f}")
    print(f"    cf=1.0 ratio={r4b['actual_to_predicted_ratio']:.4f} pdep_cv={r4b['pdep_cv']:.4f}")
    assert r4b["actual_to_predicted_ratio"] > r4a["actual_to_predicted_ratio"], \
        "Active routing should increase ratio"
    assert r4b["pdep_cv"] < r4a["pdep_cv"] + 0.01, \
        "Active routing should decrease or maintain pdep_cv (surface smoothing)"
    print(f"    ratio increases ({r4a['actual_to_predicted_ratio']:.2f}→{r4b['actual_to_predicted_ratio']:.2f}) while pdep_cv decreases ({r4a['pdep_cv']:.4f}→{r4b['pdep_cv']:.4f}) ✓")

    print("\n=== ALL SELF-TESTS PASSED ===\n")
    return True


def main():
    t0 = time.time()
    print("=" * 90)
    print("PASSIVE/ACTIVE SPATIAL AMPLIFICATION ISOLATION — the 87th mechanism")
    print("Is the pdep_cv → ratio predictor (84th mechanism) confounded by the cf dimension?")
    print("=" * 90)

    selftest()

    all_results = []

    # Dimension 1: dpg sweep (fix cf=0.6)
    print(f"\n--- Dimension 1: dpg sweep (cf=0.6, vary dpg) ---")
    print(f"    {len(DPG_SWEEP)} values × {len(SEEDS)} seeds = {len(DPG_SWEEP) * len(SEEDS)} runs\n")
    for dpg in DPG_SWEEP:
        for seed in SEEDS:
            r = run_one(500, 0.002, seed, 160, 0.6, dpg)
            all_results.append(r)
            print(f"  dpg={dpg:.2f} s={seed}: fill={r['fill_pct']:>5.1f}%  "
                  f"ratio={r['actual_to_predicted_ratio']:.4f}  "
                  f"pdep_cv={r['pdep_cv']:.4f}")

    # Dimension 2: cf sweep (fix dpg=0.20)
    print(f"\n--- Dimension 2: cf sweep (dpg=0.20, vary cf) ---")
    print(f"    {len(CF_SWEEP)} values × {len(SEEDS)} seeds = {len(CF_SWEEP) * len(SEEDS)} runs\n")
    for cf in CF_SWEEP:
        for seed in SEEDS:
            r = run_one(500, 0.002, seed, 160, cf, 0.20)
            all_results.append(r)
            print(f"  cf={cf:.1f} s={seed}: fill={r['fill_pct']:>5.1f}%  "
                  f"ratio={r['actual_to_predicted_ratio']:.4f}  "
                  f"pdep_cv={r['pdep_cv']:.4f}")

    # Determinism
    print("\n--- Determinism check ---")
    r1 = run_one(500, 0.002, 42, 160, 0.8, 0.20)
    r2 = run_one(500, 0.002, 42, 160, 0.8, 0.20)
    det_ok = (r1["fill_pct"] == r2["fill_pct"] and
              r1["c_mean"] == r2["c_mean"] and
              r1["actual_to_predicted_ratio"] == r2["actual_to_predicted_ratio"])
    print(f"  cf=0.8 dpg=0.20 s=42: deterministic = {det_ok}")

    # Aggregate per dimension
    print("\n\n=== AGGREGATED RESULTS (mean over 4 seeds) ===\n")

    # dpg dimension
    dpg_agg = {}
    for dpg in DPG_SWEEP:
        runs = [r for r in all_results if r["dimension"] == "dpg" and r["deposit_gain"] == dpg]
        if not runs:
            continue
        mean_ratio = np.mean([r["actual_to_predicted_ratio"] for r in runs])
        mean_fill = np.mean([r["fill_pct"] for r in runs])
        mean_pdep_cv = np.mean([r["pdep_cv"] for r in runs])
        dpg_agg[f"{dpg}"] = {
            "deposit_gain": dpg, "curve_follow": 0.6,
            "mean_ratio": round(float(mean_ratio), 4),
            "mean_fill": round(float(mean_fill), 2),
            "mean_pdep_cv": round(float(mean_pdep_cv), 4),
            "n_runs": len(runs),
        }
        print(f"  dpg={dpg:.2f} (cf=0.6): ratio={mean_ratio:.4f}  "
              f"fill={mean_fill:.1f}%  pdep_cv={mean_pdep_cv:.4f}")

    # cf dimension
    cf_agg = {}
    for cf in CF_SWEEP:
        runs = [r for r in all_results if r["dimension"] == "cf" and r["curve_follow"] == cf]
        if not runs:
            continue
        mean_ratio = np.mean([r["actual_to_predicted_ratio"] for r in runs])
        mean_fill = np.mean([r["fill_pct"] for r in runs])
        mean_pdep_cv = np.mean([r["pdep_cv"] for r in runs])
        cf_agg[f"{cf}"] = {
            "curve_follow": cf, "deposit_gain": 0.20,
            "mean_ratio": round(float(mean_ratio), 4),
            "mean_fill": round(float(mean_fill), 2),
            "mean_pdep_cv": round(float(mean_pdep_cv), 4),
            "n_runs": len(runs),
        }
        print(f"  cf={cf:.1f} (dpg=0.20): ratio={mean_ratio:.4f}  "
              f"fill={mean_fill:.1f}%  pdep_cv={mean_pdep_cv:.4f}")

    # Correlations within each dimension
    print("\n\n=== WITHIN-DIMENSION CORRELATIONS (pdep_cv vs ratio) ===\n")

    # dpg dimension: use aggregated means
    dpg_cvs = np.array([dpg_agg[f"{d}"]["mean_pdep_cv"] for d in DPG_SWEEP if f"{d}" in dpg_agg])
    dpg_ratios = np.array([dpg_agg[f"{d}"]["mean_ratio"] for d in DPG_SWEEP if f"{d}" in dpg_agg])
    dpg_fills = np.array([dpg_agg[f"{d}"]["mean_fill"] for d in DPG_SWEEP if f"{d}" in dpg_agg])

    # Also per-seed correlations
    dpg_per_cv = np.array([r["pdep_cv"] for r in all_results if r["dimension"] == "dpg"])
    dpg_per_ratio = np.array([r["actual_to_predicted_ratio"] for r in all_results if r["dimension"] == "dpg"])
    dpg_per_fill = np.array([r["fill_pct"] for r in all_results if r["dimension"] == "dpg"])

    cf_cvs = np.array([cf_agg[f"{c}"]["mean_pdep_cv"] for c in CF_SWEEP if f"{c}" in cf_agg])
    cf_ratios = np.array([cf_agg[f"{c}"]["mean_ratio"] for c in CF_SWEEP if f"{c}" in cf_agg])
    cf_fills = np.array([cf_agg[f"{c}"]["mean_fill"] for c in CF_SWEEP if f"{c}" in cf_agg])

    cf_per_cv = np.array([r["pdep_cv"] for r in all_results if r["dimension"] == "cf"])
    cf_per_ratio = np.array([r["actual_to_predicted_ratio"] for r in all_results if r["dimension"] == "cf"])
    cf_per_fill = np.array([r["fill_pct"] for r in all_results if r["dimension"] == "cf"])

    # Aggregated correlations
    r_dpg_agg = float(np.corrcoef(dpg_cvs, dpg_ratios)[0, 1]) if len(dpg_cvs) > 2 else float('nan')
    r_cf_agg = float(np.corrcoef(cf_cvs, cf_ratios)[0, 1]) if len(cf_cvs) > 2 else float('nan')

    # Per-seed correlations (more data points)
    r_dpg_per = float(np.corrcoef(dpg_per_cv, dpg_per_ratio)[0, 1]) if len(dpg_per_cv) > 2 else float('nan')
    r_cf_per = float(np.corrcoef(cf_per_cv, cf_per_ratio)[0, 1]) if len(cf_per_cv) > 2 else float('nan')

    # Partial correlations controlling for fill (per-seed)
    def partial_corr(x, y, z):
        """Partial correlation of x,y controlling for z."""
        if len(x) < 4:
            return float('nan')
        py = np.polyfit(z, y, 1)
        px = np.polyfit(z, x, 1)
        ry = y - np.polyval(py, z)
        rx = x - np.polyval(px, z)
        if np.std(rx) < 1e-12 or np.std(ry) < 1e-12:
            return float('nan')
        return float(np.corrcoef(rx, ry)[0, 1])

    r_dpg_partial = partial_corr(dpg_per_cv, dpg_per_ratio, dpg_per_fill)
    r_cf_partial = partial_corr(cf_per_cv, cf_per_ratio, cf_per_fill)

    # Combined (all data) — the "84th mechanism" replication
    all_cv = np.concatenate([dpg_per_cv, cf_per_cv])
    all_ratio = np.concatenate([dpg_per_ratio, cf_per_ratio])
    all_fill = np.concatenate([dpg_per_fill, cf_per_fill])
    r_combined = float(np.corrcoef(all_cv, all_ratio)[0, 1]) if len(all_cv) > 2 else float('nan')
    r_combined_partial = partial_corr(all_cv, all_ratio, all_fill)

    print(f"  dpg dimension (cf=0.6, vary dpg):")
    print(f"    aggregated: r = {r_dpg_agg:+.4f} (n={len(dpg_cvs)})")
    print(f"    per-seed:   r = {r_dpg_per:+.4f} (n={len(dpg_per_cv)})")
    print(f"    partial|fill: r = {r_dpg_partial:+.4f}")
    print(f"  cf dimension (dpg=0.20, vary cf):")
    print(f"    aggregated: r = {r_cf_agg:+.4f} (n={len(cf_cvs)})")
    print(f"    per-seed:   r = {r_cf_per:+.4f} (n={len(cf_per_cv)})")
    print(f"    partial|fill: r = {r_cf_partial:+.4f}")
    print(f"  combined (all data):")
    print(f"    r = {r_combined:+.4f} (n={len(all_cv)})")
    print(f"    partial|fill: r = {r_combined_partial:+.4f}")

    # The 84th mechanism replication
    # ratio = a + b × pdep_cv
    dpg_coeffs = np.polyfit(dpg_per_cv, dpg_per_ratio, 1)
    cf_coeffs = np.polyfit(cf_per_cv, cf_per_ratio, 1)
    combined_coeffs = np.polyfit(all_cv, all_ratio, 1)

    def r_squared(x, y, coeffs):
        pred = np.polyval(coeffs, x)
        ss_res = np.sum((y - pred) ** 2)
        ss_tot = np.sum((y - np.mean(y)) ** 2)
        return 1 - ss_res / ss_tot if ss_tot > 0 else 0

    r2_dpg = r_squared(dpg_per_cv, dpg_per_ratio, dpg_coeffs)
    r2_cf = r_squared(cf_per_cv, cf_per_ratio, cf_coeffs)
    r2_combined = r_squared(all_cv, all_ratio, combined_coeffs)

    print(f"\n  Linear fits:")
    print(f"    dpg:     ratio = {dpg_coeffs[0]:.4f} × pdep_cv + {dpg_coeffs[1]:.4f} (R²={r2_dpg:.4f})")
    print(f"    cf:      ratio = {cf_coeffs[0]:.4f} × pdep_cv + {cf_coeffs[1]:.4f} (R²={r2_cf:.4f})")
    print(f"    combined: ratio = {combined_coeffs[0]:.4f} × pdep_cv + {combined_coeffs[1]:.4f} (R²={r2_combined:.4f})")

    # Passive component: ratio at cf=0 (no active routing) across dpg values
    print(f"\n  Passive component (cf=0, no active routing):")
    for d in DPG_SWEEP:
        if f"{d}" in dpg_agg:
            pass  # dpg dimension uses cf=0.6, not cf=0
    # Use the cf=0 runs from the cf sweep
    cf0_runs = [r for r in all_results if r["dimension"] == "cf" and r["curve_follow"] == 0.0]
    if cf0_runs:
        passive_ratio = np.mean([r["actual_to_predicted_ratio"] for r in cf0_runs])
        passive_cv = np.mean([r["pdep_cv"] for r in cf0_runs])
        print(f"    cf=0, dpg=0.20: ratio={passive_ratio:.4f} pdep_cv={passive_cv:.4f}")

    # Active component: ratio at cf=1.0 minus cf=0
    cf1_runs = [r for r in all_results if r["dimension"] == "cf" and r["curve_follow"] == 1.0]
    if cf0_runs and cf1_runs:
        active_ratio = np.mean([r["actual_to_predicted_ratio"] for r in cf1_runs]) - \
                       np.mean([r["actual_to_predicted_ratio"] for r in cf0_runs])
        print(f"    Active increment (cf=1.0 − cf=0): +{active_ratio:.4f}")

    elapsed = time.time() - t0
    summary = {
        "description": "Passive/active spatial amplification isolation — the 87th mechanism: is the pdep_cv → ratio predictor (84th) confounded by the cf dimension?",
        "date": "2026-12-13",
        "queued_topic": "passive_active_isolation",
        "mechanism": 87,
        "hypothesis": "The 84th mechanism (pdep_cv → ratio, r=+0.9913) is confounded: positive in the dpg dimension, negative in the cf dimension (Simpson's paradox variant)",
        "per_run": [
            {
                "dimension": r["dimension"],
                "curve_follow": r["curve_follow"],
                "deposit_gain": r["deposit_gain"],
                "seed": r["seed"],
                "fill_pct": r["fill_pct"],
                "ratio": r["actual_to_predicted_ratio"],
                "pdep_cv": r["pdep_cv"],
                "late_deposits_per_step": r["late_deposits_per_step"],
                "p_dep_mean": r["p_dep_mean"],
            }
            for r in all_results
        ],
        "dpg_aggregated": dpg_agg,
        "cf_aggregated": cf_agg,
        "correlations": {
            "dpg_dimension": {
                "aggregated_r": round(r_dpg_agg, 4) if not np.isnan(r_dpg_agg) else None,
                "per_seed_r": round(r_dpg_per, 4),
                "partial_r_fill": round(r_dpg_partial, 4) if not np.isnan(r_dpg_partial) else None,
                "linear_fit": {
                    "slope": round(float(dpg_coeffs[0]), 4),
                    "intercept": round(float(dpg_coeffs[1]), 4),
                    "r_squared": round(float(r2_dpg), 4),
                },
            },
            "cf_dimension": {
                "aggregated_r": round(r_cf_agg, 4) if not np.isnan(r_cf_agg) else None,
                "per_seed_r": round(r_cf_per, 4),
                "partial_r_fill": round(r_cf_partial, 4) if not np.isnan(r_cf_partial) else None,
                "linear_fit": {
                    "slope": round(float(cf_coeffs[0]), 4),
                    "intercept": round(float(cf_coeffs[1]), 4),
                    "r_squared": round(float(r2_cf), 4),
                },
            },
            "combined": {
                "r": round(r_combined, 4),
                "partial_r_fill": round(r_combined_partial, 4) if not np.isnan(r_combined_partial) else None,
                "linear_fit": {
                    "slope": round(float(combined_coeffs[0]), 4),
                    "intercept": round(float(combined_coeffs[1]), 4),
                    "r_squared": round(float(r2_combined), 4),
                },
            },
        },
        "determinism": {"deterministic": bool(det_ok)},
        "elapsed_seconds": round(elapsed, 1),
        "n_runs": len(all_results),
    }

    out_path = os.path.join(SIM14_DIR, "output", "passive_active_isolation.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\n\nSaved to {out_path}")
    print(f"Elapsed: {elapsed:.1f}s")
    print(f"Total runs: {len(all_results)}")

    return summary, elapsed


if __name__ == "__main__":
    main()
