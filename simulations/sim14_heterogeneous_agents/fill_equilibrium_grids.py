"""
Does the fill power law hold at other grid sizes? (queued-topic #306)

Session 122 found fill ∝ n^0.276 × decay^-0.498 (R²=0.884) at 160×160 with
focal_bias=0.3. The absolute-spatial-scale principle (#234, Session 85)
predicts the n-exponent α should change with grid size — the focal bias
(1-cell step) is a global absolute spatial scale that is less effective
on larger grids.

TEST:
  - Run the fill equilibrium sweep at 80×80 and 320×320
  - Load existing 160×160 data from fill_equilibrium.json
  - Fit the power law at each grid size separately
  - Compare α, β, C across grid sizes

PREDICTION:
  - α should DECREASE on larger grids (focal bias less effective → less fill
    per termite → weaker n-scaling). Or α could be universal if the scaling
    is a fundamental property of the curvature channel's deposit/decay
    dynamics, independent of the focal bias's grid-size interaction.

  - C should DECREASE on larger grids (less fill at the same n, decay).

METHODOLOGY:
  - mode="hetero", g=0 (no boundary — Session 112 showed <1pp effect)
  - focal_bias=0.3, home_jitter=10.0, jitter_mode="per_step"
  - Filter fill < 95% (unsaturated regime)
  - Fit fill = C × n^α × decay^β via log-linear regression
  - Determinism: run one config twice, diff
"""

import os
import sys
import json
import time
import numpy as np

SIM14_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SIM14_DIR)
import sim14 as I14  # noqa: E402

JITTER = 10.0
SEEDS_80 = [42, 123, 256, 999]
SEEDS_320 = [42, 999]

# 80×80 grid — fast runs
GRID_80 = 80
N_VALUES_80 = [100, 200, 500, 1000]
DECAYS_80 = [0.004, 0.008, 0.016, 0.032]

# 320×320 grid — slower runs
GRID_320 = 320
N_VALUES_320 = [2000, 4000, 8000]
DECAYS_320 = [0.002, 0.008]


# --------------------------------------------------------------------------#
# Run one simulation
# --------------------------------------------------------------------------#

def run_one(grid, n, decay, seed):
    """Run one fill equilibrium simulation and return fill_pct."""
    p = I14.curvature_params(0.0)
    p["grid_size"] = grid
    p["n_termites"] = n
    p["material_decay"] = decay
    p["movement_bias"] = 0.3
    p["home_jitter"] = JITTER
    p["jitter_mode"] = "per_step"
    r = I14.run_two_region_hetero(p, seed=seed, n_seeds=2, mode="hetero")
    s = r["summary"]
    cells = s["final_n_structure_cells"]
    fill = 100.0 * cells / (grid * grid)
    return {
        "n": n,
        "decay": decay,
        "seed": seed,
        "grid": grid,
        "cells": cells,
        "fill_pct": round(fill, 2),
        "h7": s["crossed_h7"],
    }


# --------------------------------------------------------------------------#
# Run grid sweep
# --------------------------------------------------------------------------#

def run_grid_sweep(grid, n_values, decays, seeds, label):
    """Run a sweep at one grid size. Returns list of (n, decay, mean_fill, runs)."""
    t0 = time.time()
    results = []
    for n in n_values:
        for decay in decays:
            runs = []
            for sd in seeds:
                m = run_one(grid, n, decay, sd)
                runs.append(m)
            mean_fill = np.mean([m["fill_pct"] for m in runs])
            results.append({
                "n": n,
                "decay": decay,
                "mean_fill": round(mean_fill, 2),
                "runs": runs,
            })
            print(f"  [{label}] n={n:>6} decay={decay:.4f} "
                  f"fill={mean_fill:.2f}% "
                  f"({time.time()-t0:.0f}s elapsed)")

    return results, time.time() - t0


# --------------------------------------------------------------------------#
# Fit power law
# --------------------------------------------------------------------------#

def fit_power_law(data):
    """Fit fill = C × n^α × decay^β via log-linear regression.

    data: list of (n, decay, fill_pct) tuples (fill < 95%).
    Returns dict with C, alpha, beta, r2, formula.
    """
    if len(data) < 4:
        return {"C": None, "alpha": None, "beta": None, "r2": None,
                "formula": "insufficient data", "n_points": len(data)}

    ns = np.array([d[0] for d in data], dtype=float)
    decays = np.array([d[1] for d in data], dtype=float)
    fills = np.array([d[2] for d in data], dtype=float)

    log_n = np.log(ns)
    log_decay = np.log(decays)
    log_fill = np.log(fills)

    A = np.column_stack([np.ones(len(data)), log_n, log_decay])
    coefs, _, _, _ = np.linalg.lstsq(A, log_fill, rcond=None)
    log_C, alpha, beta = coefs
    C = np.exp(log_C)

    preds = C * ns**alpha * decays**beta
    ss_res = np.sum((fills - preds)**2)
    ss_tot = np.sum((fills - np.mean(fills))**2)
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0

    return {
        "C": C,
        "alpha": alpha,
        "beta": beta,
        "r2": r2,
        "formula": f"fill = {C:.4f} × n^{alpha:.4f} × decay^{beta:.4f}",
        "n_points": len(data),
        "predictions": [
            {"n": int(d[0]), "decay": d[1], "actual": d[2],
             "predicted": round(float(C * d[0]**alpha * d[1]**beta), 2)}
            for d in data
        ],
    }


# --------------------------------------------------------------------------#
# Load existing 160×160 data
# --------------------------------------------------------------------------#

def load_160_data():
    """Load the existing 160×160 fill equilibrium data."""
    path = os.path.join(SIM14_DIR, "output", "fill_equilibrium.json")
    if not os.path.exists(path):
        print(f"  WARNING: {path} not found, no 160×160 data")
        return []

    with open(path) as f:
        d = json.load(f)

    data = []
    for dp in d.get("data_points", []):
        if dp["fill_pct"] < 95.0:
            data.append((dp["n"], dp["decay"], dp["fill_pct"]))
    return data


# --------------------------------------------------------------------------#
# Main
# --------------------------------------------------------------------------#

def main():
    t0 = time.time()
    print("=" * 80)
    print("FILL EQUILIBRIUM — GRID-SIZE SCALING (queued-topic #306)")
    print("=" * 80)

    all_results = {
        "description": "Fill power law at multiple grid sizes — #306",
        "date": "2026-12-01",
        "focal_bias": 0.3,
        "home_jitter": JITTER,
        "jitter_mode": "per_step",
    }

    # --- 160×160 (existing data) ---
    print("\n--- 160×160: Loading existing data ---")
    data_160 = load_160_data()
    print(f"  {len(data_160)} unsaturated data points loaded")
    fit_160 = fit_power_law(data_160)
    print(f"  Fit: {fit_160['formula']}")
    print(f"  R² = {fit_160['r2']:.4f}, n_points = {fit_160['n_points']}")
    all_results["grid_160"] = {
        "fit": fit_160,
        "data": [{"n": d[0], "decay": d[1], "fill_pct": d[2]} for d in data_160],
    }

    # --- 80×80 (new runs) ---
    print("\n--- 80×80: Running sweep ---")
    data_80_raw, elapsed_80 = run_grid_sweep(
        GRID_80, N_VALUES_80, DECAYS_80, SEEDS_80, "80x80")
    data_80 = [(r["n"], r["decay"], r["mean_fill"])
              for r in data_80_raw if r["mean_fill"] < 95.0]
    fit_80 = fit_power_law(data_80)
    print(f"\n  Fit: {fit_80['formula']}")
    print(f"  R² = {fit_80['r2']:.4f}, n_points = {fit_80['n_points']}")
    print(f"  Elapsed: {elapsed_80:.0f}s")
    all_results["grid_80"] = {
        "fit": fit_80,
        "data": [{"n": d[0], "decay": d[1], "fill_pct": d[2]} for d in data_80],
        "raw_runs": data_80_raw,
        "elapsed_seconds": round(elapsed_80, 1),
    }

    # --- 320×320 (new runs) ---
    print("\n--- 320×320: Running sweep ---")
    data_320_raw, elapsed_320 = run_grid_sweep(
        GRID_320, N_VALUES_320, DECAYS_320, SEEDS_320, "320x320")
    data_320 = [(r["n"], r["decay"], r["mean_fill"])
               for r in data_320_raw if r["mean_fill"] < 95.0]
    fit_320 = fit_power_law(data_320)
    print(f"\n  Fit: {fit_320['formula']}")
    print(f"  R² = {fit_320['r2']:.4f}, n_points = {fit_320['n_points']}")
    print(f"  Elapsed: {elapsed_320:.0f}s")
    all_results["grid_320"] = {
        "fit": fit_320,
        "data": [{"n": d[0], "decay": d[1], "fill_pct": d[2]} for d in data_320],
        "raw_runs": data_320_raw,
        "elapsed_seconds": round(elapsed_320, 1),
    }

    # --- Comparison ---
    print("\n" + "=" * 80)
    print("COMPARISON")
    print("=" * 80)
    print(f"\n  {'Grid':>10}  {'α (n-exp)':>12}  {'β (decay-exp)':>14}  "
          f"{'C':>10}  {'R²':>8}  {'n_pts':>6}")
    for label, key in [("80×80", "grid_80"), ("160×160", "grid_160"),
                       ("320×320", "grid_320")]:
        f = all_results[key]["fit"]
        if f["alpha"] is not None:
            print(f"  {label:>10}  {f['alpha']:>12.4f}  {f['beta']:>14.4f}  "
                  f"{f['C']:>10.4f}  {f['r2']:>8.4f}  {f['n_points']:>6}")
        else:
            print(f"  {label:>10}  insufficient data ({f['n_points']} points)")

    # Does α change?
    if (fit_80["alpha"] is not None and fit_160["alpha"] is not None
            and fit_320["alpha"] is not None):
        alpha_80, alpha_160, alpha_320 = fit_80["alpha"], fit_160["alpha"], fit_320["alpha"]
        print(f"\n  α trend: 80×80={alpha_80:.4f} → 160×160={alpha_160:.4f} "
              f"→ 320×320={alpha_320:.4f}")
        if alpha_320 < alpha_80:
            print("  α DECREASES with grid size — the absolute-spatial-scale "
                  "principle is confirmed: the focal bias's n-scaling weakens "
                  "on larger grids.")
        elif alpha_320 > alpha_80:
            print("  α INCREASES with grid size — opposite to the absolute-"
                  "spatial-scale prediction. The scaling may be a fundamental "
                  "property of the curvature channel.")
        else:
            print("  α is approximately UNIVERSAL — the scaling is a "
                  "fundamental property of the curvature channel's "
                  "deposit/decay dynamics, independent of grid size.")
    else:
        print("\n  Insufficient data at one or more grid sizes to compare.")

    # --- Determinism check ---
    print("\n--- Determinism check (80×80, n=500, decay=0.008, seed=42) ---")
    r1 = run_one(GRID_80, 500, 0.008, 42)
    r2 = run_one(GRID_80, 500, 0.008, 42)
    det_ok = r1["cells"] == r2["cells"]
    print(f"  Run 1: cells={r1['cells']} fill={r1['fill_pct']:.2f}%")
    print(f"  Run 2: cells={r2['cells']} fill={r2['fill_pct']:.2f}%")
    print(f"  Deterministic: {det_ok}")
    all_results["determinism"] = {
        "run1_cells": r1["cells"], "run2_cells": r2["cells"],
        "deterministic": det_ok,
    }

    all_results["total_elapsed_seconds"] = round(time.time() - t0, 1)

    # Save
    out_path = os.path.join(SIM14_DIR, "output", "fill_equilibrium_grids.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(all_results, f, indent=2)
    print(f"\n\nSaved to {out_path}")
    print(f"Total elapsed: {time.time() - t0:.0f}s")

    return all_results


if __name__ == "__main__":
    main()
