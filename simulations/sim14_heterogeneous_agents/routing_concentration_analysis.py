"""
Routing concentration analysis — queued-topics #319 + #320

#319: Can the routing concentration factor be predicted from the
curvature contrast? The 83rd mechanism (Session 132) found the factor is
~2.04 (CV=0.088) but weakly fill-dependent (2.31 at 30% → 1.88 at 93%).
Does it correlate with c_std/|c_mean|, or p_dep_std/p_dep_mean (CV)?

#320: Is the 2× routing concentration factor constant across grid sizes?
The absolute-spatial-scale principle predicts it might shift at 80×80
and 320×320.

METHODOLOGY: re-derive from existing JSON (#319) + new runs at 80×80 and
320×320 at matched density (#320). No boundary (hetero, g=0), focal
bias=0.3, curvature channel. Determinism verified.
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

SEEDS = [42, 999]
STEPS = 1000
SAMPLE = 25
JITTER = 10.0


# --------------------------------------------------------------------------#
# #319: Analysis of existing curvature_distribution.json
# --------------------------------------------------------------------------#

def analyze_existing():
    """Re-derive the curvature contrast → ratio correlation from existing JSON."""
    json_path = os.path.join(SIM14_DIR, "output", "curvature_distribution.json")
    with open(json_path) as f:
        data = json.load(f)

    curve_runs = [r for r in data["per_run"] if r["tag"] == "curve"]

    print("=" * 90)
    print("#319: Routing concentration factor vs curvature contrast")
    print("=" * 90)

    # Compute contrast measures for each curve run
    results = []
    for r in curve_runs:
        cs = r["curvature_stats"]
        c_mean = cs["c_mean"]
        c_std = cs["c_std"]
        p_dep_mean = cs["p_dep_mean"]
        p_dep_std = cs["p_dep_std"]
        ratio = r["actual_to_predicted_ratio"]
        fill = r["fill_pct"]

        # Contrast measures
        c_contrast = c_std / max(abs(c_mean), 1e-12) if abs(c_mean) > 1e-12 else float('inf')
        pdep_cv = p_dep_std / max(p_dep_mean, 1e-12)
        pdep_contrast = p_dep_std  # absolute spread

        results.append({
            "n": r["n"], "seed": r["seed"], "fill": fill,
            "ratio": ratio,
            "c_contrast": c_contrast,
            "pdep_cv": pdep_cv,
            "pdep_std": p_dep_std,
            "c_std": c_std,
            "c_mean": c_mean,
            "p_dep_mean": p_dep_mean,
        })

    # Print table
    print(f"\n{'n':>5} {'seed':>4} {'fill':>6} {'ratio':>7} {'c_std/|c_mean|':>15} "
          f"{'pdep_cv':>8} {'pdep_std':>9} {'c_std':>8} {'|c_mean|':>10}")
    print("-" * 90)
    for r in results:
        print(f"{r['n']:>5} {r['seed']:>4} {r['fill']:>5.1f}% {r['ratio']:>7.4f} "
              f"{r['c_contrast']:>15.2f} {r['pdep_cv']:>8.4f} {r['pdep_std']:>9.4f} "
              f"{r['c_std']:>8.4f} {abs(r['c_mean']):>10.6f}")

    # Correlations
    ratios = np.array([r["ratio"] for r in results])
    fills = np.array([r["fill"] for r in results])

    # c_std/|c_mean| is degenerate when c_mean → 0 (n=2500); use log or cap
    c_contrasts = np.array([min(r["c_contrast"], 1000) for r in results])
    pdep_cvs = np.array([r["pdep_cv"] for r in results])
    pdep_stds = np.array([r["pdep_std"] for r in results])

    # Pearson correlation
    def pearson(x, y):
        if len(x) < 2:
            return 0.0
        r = np.corrcoef(x, y)[0, 1]
        return r

    print(f"\n--- Correlations (ratio vs contrast measure) ---")
    print(f"  ratio vs fill:           r = {pearson(fills, ratios):+.4f}")
    print(f"  ratio vs c_std/|c_mean|: r = {pearson(c_contrasts, ratios):+.4f} (capped at 1000)")
    print(f"  ratio vs pdep_cv:        r = {pearson(pdep_cvs, ratios):+.4f}")
    print(f"  ratio vs pdep_std:       r = {pearson(pdep_stds, ratios):+.4f}")

    # The key test: does pdep_cv predict the ratio?
    # If ratio = 1 + k * pdep_cv, fit k
    # Or: ratio = a + b * pdep_cv
    from numpy.polynomial import polynomial as P
    coeffs = np.polyfit(pdep_cvs, ratios, 1)
    pred_ratios = np.polyval(coeffs, pdep_cvs)
    ss_res = np.sum((ratios - pred_ratios) ** 2)
    ss_tot = np.sum((ratios - np.mean(ratios)) ** 2)
    r_squared = 1 - ss_res / ss_tot if ss_tot > 0 else 0
    print(f"\n--- Linear fit: ratio = {coeffs[0]:.4f} × pdep_cv + {coeffs[1]:.4f} (R²={r_squared:.4f}) ---")

    # Also: ratio vs fill (the existing observation)
    coeffs_fill = np.polyfit(fills, ratios, 1)
    pred_fill = np.polyval(coeffs_fill, fills)
    ss_res_f = np.sum((ratios - pred_fill) ** 2)
    r_sq_fill = 1 - ss_res_f / ss_tot if ss_tot > 0 else 0
    print(f"--- Linear fit: ratio = {coeffs_fill[0]:.6f} × fill + {coeffs_fill[1]:.4f} (R²={r_sq_fill:.4f}) ---")

    # Check: is pdep_cv a better predictor than fill?
    # Partial correlation: ratio vs pdep_cv controlling for fill
    # Simple approach: residuals of ratio~fill vs residuals of pdep_cv~fill
    res_ratio = ratios - pred_fill
    pred_pdepcv_from_fill = np.polyval(np.polyfit(fills, pdep_cvs, 1), fills)
    res_pdepcv = pdep_cvs - pred_pdepcv_from_fill
    partial_r = pearson(res_pdepcv, res_ratio)
    print(f"\n--- Partial correlation (ratio vs pdep_cv | fill): r = {partial_r:+.4f} ---")

    # Also try: ratio = a + b/pdep_cv (inverse — higher CV = higher ratio?)
    # Or: ratio = a + b * fill^c
    # Let's also check Spearman (rank) correlation
    from numpy.polynomial import polynomial as P
    # Also try: rank (Spearman) correlation — Pearson on ranks
    def spearman(x, y):
        rx = np.argsort(np.argsort(x)).astype(float)
        ry = np.argsort(np.argsort(y)).astype(float)
        return float(np.corrcoef(rx, ry)[0, 1])
    sp_fill = spearman(fills, ratios)
    sp_pdep_cv = spearman(pdep_cvs, ratios)
    sp_pdep_std = spearman(pdep_stds, ratios)
    print(f"\n--- Spearman rank correlations ---")
    print(f"  ratio vs fill:     ρ = {sp_fill:+.4f}")
    print(f"  ratio vs pdep_cv:  ρ = {sp_pdep_cv:+.4f}")
    print(f"  ratio vs pdep_std: ρ = {sp_pdep_std:+.4f}")

    return {
        "per_run": [
            {
                "n": r["n"], "seed": r["seed"], "fill_pct": r["fill"],
                "ratio": round(r["ratio"], 6),
                "c_contrast": round(r["c_contrast"], 4),
                "pdep_cv": round(r["pdep_cv"], 6),
                "pdep_std": round(r["pdep_std"], 6),
                "c_std": round(r["c_std"], 6),
                "c_mean": round(r["c_mean"], 8),
            }
            for r in results
        ],
        "correlations": {
            "pearson_ratio_vs_fill": round(float(pearson(fills, ratios)), 4),
            "pearson_ratio_vs_c_contrast": round(float(pearson(c_contrasts, ratios)), 4),
            "pearson_ratio_vs_pdep_cv": round(float(pearson(pdep_cvs, ratios)), 4),
            "pearson_ratio_vs_pdep_std": round(float(pearson(pdep_stds, ratios)), 4),
            "linear_fit_pdep_cv": {
                "slope": round(float(coeffs[0]), 4),
                "intercept": round(float(coeffs[1]), 4),
                "r_squared": round(float(r_squared), 4),
            },
            "linear_fit_fill": {
                "slope": round(float(coeffs_fill[0]), 6),
                "intercept": round(float(coeffs_fill[1]), 4),
                "r_squared": round(float(r_sq_fill), 4),
            },
            "partial_correlation_ratio_vs_pdepcv_given_fill": round(float(partial_r), 4),
            "spearman_ratio_vs_fill": round(float(sp_fill), 4),
            "spearman_ratio_vs_pdep_cv": round(float(sp_pdep_cv), 4),
            "spearman_ratio_vs_pdep_std": round(float(sp_pdep_std), 4),
        },
    }


# --------------------------------------------------------------------------#
# #320: Grid-size sweep — is the routing concentration factor constant?
# --------------------------------------------------------------------------#

def make_params(n, decay, grid_size, curve=True):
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
    if curve:
        p["curve_follow"] = 0.6
        p["deposit_prob_gain"] = 0.85
        p["excavate_prob_gain"] = 0.60
        p["excavate_prob_base"] = 0.05
    else:
        p["curve_follow"] = 0.0
        p["deposit_prob_gain"] = 0.0
        p["excavate_prob_gain"] = 0.0
        p["excavate_prob_base"] = 0.0
    return p


def run_one(n, decay, seed, grid_size, curve=True):
    """Run one simulation, capturing curvature distribution + rates."""
    p = make_params(n, decay, grid_size, curve)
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
        "grid": size, "n": n, "decay": decay, "seed": seed, "curve": curve,
        "tag": "curve" if curve else "nocurve",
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


def run_grid_sweep():
    """Run at 80×80 and 320×320 at matched density (~23.4/kc)."""
    print("\n" + "=" * 90)
    print("#320: Grid-size sweep — is the routing concentration factor constant?")
    print("=" * 90)

    # Matched density ~23.4/kc = 23.4 termites per 1000 cells
    # 80×80 (6400 cells): n = 150
    # 160×160 (25600 cells): n = 600 (but existing data has n=500)
    # 320×320 (102400 cells): n = 2400

    # For comparison with existing 160×160 data at n=500 (~19.5/kc):
    # 80×80: n=125, 320×320: n=2000

    # Also include higher densities for more data points
    GRID_CONFIGS = [
        (80, [(125, 0.002), (250, 0.002), (500, 0.002)]),
        (320, [(2000, 0.002), (4000, 0.002)]),
    ]

    all_results = []
    for grid_size, combos in GRID_CONFIGS:
        print(f"\n--- Grid {grid_size}×{grid_size} ---")
        for (n, decay) in combos:
            for seed in SEEDS:
                for curve in [True, False]:
                    r = run_one(n, decay, seed, grid_size, curve=curve)
                    all_results.append(r)
                    print(f"  {grid_size}×{grid_size} n={n:>5} s={seed} {r['tag']:>7}: "
                          f"fill={r['fill_pct']:>5.1f}%  ratio={r['actual_to_predicted_ratio']:.4f}  "
                          f"pdep_cv={r['pdep_cv']:.4f}  p_dep={r['p_dep_mean']:.4f}")

    # Compare curve ratios across grids
    curve_results = [r for r in all_results if r["tag"] == "curve"]
    print(f"\n--- Curve ratio comparison across grids ---")
    print(f"{'grid':>5} {'n':>5} {'seed':>4} {'fill':>6} {'ratio':>7} {'pdep_cv':>8}")
    for r in curve_results:
        print(f"{r['grid']:>5} {r['n']:>5} {r['seed']:>4} {r['fill_pct']:>5.1f}% "
              f"{r['actual_to_predicted_ratio']:>7.4f} {r['pdep_cv']:>8.4f}")

    # Per-grid ratio stats
    print(f"\n--- Per-grid ratio stats (curve only) ---")
    for grid_size in [80, 320]:
        grid_ratios = [r["actual_to_predicted_ratio"] for r in curve_results if r["grid"] == grid_size]
        if grid_ratios:
            mean_r = np.mean(grid_ratios)
            std_r = np.std(grid_ratios)
            cv = std_r / max(abs(mean_r), 1e-9)
            print(f"  {grid_size}×{grid_size}: mean={mean_r:.4f}, std={std_r:.4f}, CV={cv:.4f} (n={len(grid_ratios)})")

    # Also compare with 160×160 from existing data
    json_path = os.path.join(SIM14_DIR, "output", "curvature_distribution.json")
    with open(json_path) as f:
        existing = json.load(f)
    existing_curve = [r for r in existing["per_run"] if r["tag"] == "curve"]
    existing_ratios = [r["actual_to_predicted_ratio"] for r in existing_curve]
    if existing_ratios:
        mean_160 = np.mean(existing_ratios)
        std_160 = np.std(existing_ratios)
        cv_160 = std_160 / max(abs(mean_160), 1e-9)
        print(f"  160×160: mean={mean_160:.4f}, std={std_160:.4f}, CV={cv_160:.4f} (n={len(existing_ratios)})")

    return all_results


# --------------------------------------------------------------------------#
# Self-test
# --------------------------------------------------------------------------#

def selftest():
    print("\n=== SELF-TEST ===\n")
    # Test 1: existing data analysis runs
    print("  Test 1: existing data analysis...")
    a = analyze_existing()
    assert len(a["per_run"]) == 6, "Should have 6 curve runs"
    print(f"    {len(a['per_run'])} curve runs analyzed ✓")

    # Test 2: grid sweep at 80×80
    print("\n  Test 2: 80×80 run...")
    r = run_one(125, 0.002, 42, 80, curve=True)
    assert r["n_surface"] > 0, "Should have surface cells"
    assert r["actual_to_predicted_ratio"] > 0
    print(f"    fill={r['fill_pct']:.1f}%, ratio={r['actual_to_predicted_ratio']:.4f} ✓")

    # Test 3: no-curvature control
    print("\n  Test 3: no-curvature control at 80×80...")
    r_nc = run_one(125, 0.002, 42, 80, curve=False)
    assert abs(r_nc["p_dep_mean"] - 0.01) < 1e-6 or r_nc["p_dep_mean"] == 0.0
    print(f"    p_dep_mean={r_nc['p_dep_mean']:.6f} (expect ~0.01) ✓")

    # Test 4: determinism
    print("\n  Test 4: determinism...")
    r1 = run_one(250, 0.002, 42, 80, curve=True)
    r2 = run_one(250, 0.002, 42, 80, curve=True)
    assert r1["fill_pct"] == r2["fill_pct"] and r1["c_mean"] == r2["c_mean"]
    print(f"    Identical ✓")

    print("\n=== ALL SELF-TESTS PASSED ===\n")
    return True


# --------------------------------------------------------------------------#
# Main
# --------------------------------------------------------------------------#

def main():
    t0 = time.time()
    print("=" * 90)
    print("ROUTING CONCENTRATION ANALYSIS — queued-topics #319 + #320")
    print("=" * 90)

    selftest()

    # #319: analyze existing data
    analysis_319 = analyze_existing()

    # #320: grid-size sweep
    grid_results = run_grid_sweep()

    # Determinism check for 320×320
    print("\n--- Determinism check (320×320) ---")
    r1 = run_one(2000, 0.002, 42, 320, curve=True)
    r2 = run_one(2000, 0.002, 42, 320, curve=True)
    det_ok = (r1["fill_pct"] == r2["fill_pct"] and
              r1["c_mean"] == r2["c_mean"] and
              r1["actual_to_predicted_ratio"] == r2["actual_to_predicted_ratio"])
    print(f"  320×320 n=2000 s=42: deterministic = {det_ok}")

    # Compile summary
    elapsed = time.time() - t0

    # Per-grid ratio stats
    curve_grid = [r for r in grid_results if r["tag"] == "curve"]
    grid_stats = {}
    for gs in [80, 320]:
        ratios = [r["actual_to_predicted_ratio"] for r in curve_grid if r["grid"] == gs]
        if ratios:
            grid_stats[f"{gs}x{gs}"] = {
                "mean": round(float(np.mean(ratios)), 4),
                "std": round(float(np.std(ratios)), 4),
                "cv": round(float(np.std(ratios) / max(abs(np.mean(ratios)), 1e-9)), 4),
                "n_runs": len(ratios),
            }

    summary = {
        "description": "Routing concentration analysis — #319 (curvature contrast) + #320 (grid-size independence)",
        "date": "2026-12-08",
        "queued_topics": [319, 320],
        "analysis_319": analysis_319,
        "grid_results": [
            {
                "grid": r["grid"], "n": r["n"], "decay": r["decay"],
                "seed": r["seed"], "tag": r["tag"],
                "fill_pct": r["fill_pct"],
                "late_fill_pct": r["late_fill_pct"],
                "late_deposits_per_step": r["late_deposits_per_step"],
                "c_mean": r["c_mean"], "c_std": r["c_std"],
                "p_dep_mean": r["p_dep_mean"], "p_dep_std": r["p_dep_std"],
                "pdep_cv": r["pdep_cv"],
                "n_surface": r["n_surface"], "n_struct": r["n_struct"],
                "predicted_dep_rate": r["predicted_dep_rate"],
                "actual_to_predicted_ratio": r["actual_to_predicted_ratio"],
            }
            for r in grid_results
        ],
        "grid_ratio_stats": grid_stats,
        "determinism_320": {"deterministic": bool(det_ok)},
        "elapsed_seconds": round(elapsed, 1),
    }

    out_path = os.path.join(SIM14_DIR, "output", "routing_concentration_analysis.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\n\nSaved to {out_path}")
    print(f"Elapsed: {elapsed:.1f}s")

    return summary, elapsed


if __name__ == "__main__":
    main()
