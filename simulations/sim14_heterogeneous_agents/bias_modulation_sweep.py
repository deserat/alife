"""
Bias modulation sweep — can the fill power law predict the focal bias's
fill modulation? (queued-topic #307)

Session 122 found fill ∝ n^0.28 / √decay (R²=0.884) at bias=0.3 on 160×160.
Session 120 found a stronger bias LOWERS fill (bias=0.3→43.7%, 0.5→33.4%,
0.9→26.7% at n=3000, decay=0.002). The question: is the bias modulation
SEPARABLE from n and decay? If fill = C × n^α × decay^β × g(bias), then
the ratio fill(bias)/fill(0.3) should be constant across (n, decay).

If it's NOT separable, the n-exponent α itself depends on bias — a
three-way interaction that would deepen the 76th mechanism (Session 126:
α is grid-size-specific) to "α is also bias-specific."

EXISTING DATA (bias=0.3, no boundary, hetero):
  fill_equilibrium.json — 25 points, (n, decay) across the range.
  focal_bias_ceiling_sweep.json — bias=0.3/0.5/0.7/0.9 at decay=0.002,
    n=2000/2500/3000 (WITH boundary g=0.001 — but Session 112 showed
    boundary adds <1pp to fill, so these are equivalent to no-boundary
    for fill purposes).

NEW DATA: bias=0.5 and 0.7 at (n, decay) combos that match the bias=0.3
data points — 3 decays × 2 n values × 4 seeds × 2 biases = 48 runs.

METHODOLOGY:
  - No boundary (hetero, g=0) — same as fill_equilibrium.py.
  - Determinism: run twice, diff.
  - Separability test: compute fill(bias)/fill(0.3) at each (n, decay)
    and check if the ratio is constant (CV < 5%).
  - Three-parameter fit: fill = C × n^α × decay^β × bias^γ.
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

# New runs: bias=0.5 and 0.7 at selected (n, decay) combos
NEW_BIASES = [0.5, 0.7]
NEW_N_VALUES = [1000, 2500]
NEW_DECAYS = [0.002, 0.004, 0.008]


# --------------------------------------------------------------------------#
# Load existing bias=0.3 data
# --------------------------------------------------------------------------#

def load_bias03_data():
    """Load fill data from fill_equilibrium.json (bias=0.3, no boundary)."""
    path = os.path.join(SIM14_DIR, "output", "fill_equilibrium.json")
    data = {}
    if os.path.exists(path):
        with open(path) as f:
            d = json.load(f)
        for dp in d.get("data_points", []):
            n = dp["n"]
            decay = dp["decay"]
            fill = dp["fill_pct"]
            # Use the first occurrence (avoid duplicates from merged sources)
            key = (n, decay)
            if key not in data:
                data[key] = fill
    return data


def load_focal_bias_data():
    """Load fill data from focal_bias_ceiling_sweep.json.

    These have the boundary (dual g=0.001) but Session 112 showed the
    boundary adds <1pp to fill. We load them for the decay=0.002 data
    at bias=0.5 and 0.7 (which we don't re-run).
    """
    path = os.path.join(SIM14_DIR, "output", "focal_bias_ceiling_sweep.json")
    data = {}  # (bias, n, decay) -> mean_fill
    if os.path.exists(path):
        with open(path) as f:
            d = json.load(f)
        for k, v in d.items():
            if not k.startswith("bias_"):
                continue
            for nk, nv in v.items():
                if isinstance(nv, dict) and "mean_fill" in nv:
                    bias = nv["movement_bias"]
                    n = nv["n_termites"]
                    decay = d.get("decay", 0.002)  # all at decay=0.002
                    data[(bias, n, decay)] = nv["mean_fill"]
    return data


# --------------------------------------------------------------------------#
# Run new simulations
# --------------------------------------------------------------------------#

def make_params(n_termites, decay, bias):
    """No boundary (hetero, g=0), with focal bias."""
    p = I14.curvature_params(0.0)
    p["grid_size"] = GRID
    p["n_termites"] = n_termites
    p["material_decay"] = decay
    p["movement_bias"] = bias
    p["home_jitter"] = JITTER
    p["jitter_mode"] = "per_step"
    return p


def run_one(n, decay, bias, seed):
    """Run one simulation and return fill_pct."""
    p = make_params(n, decay, bias)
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


def run_new_sweep():
    """Run new simulations at bias=0.5 and 0.7."""
    t0 = time.time()
    results = {
        "description": "Bias modulation sweep — new bias=0.5 and 0.7 data",
        "grid": GRID,
        "jitter": JITTER,
        "seeds": SEEDS,
        "biases": NEW_BIASES,
        "n_values": NEW_N_VALUES,
        "decays": NEW_DECAYS,
        "date": "2026-12-02",
    }

    new_data = []
    for bias in NEW_BIASES:
        print(f"\n--- bias={bias} ---")
        for n in NEW_N_VALUES:
            for decay in NEW_DECAYS:
                fills = []
                for sd in SEEDS:
                    m = run_one(n, decay, bias, sd)
                    fills.append(m)
                    print(f"  n={n:>5} decay={decay:.4f} bias={bias} s={sd}: "
                          f"fill={m['fill_pct']:.2f}% h7={m['h7']}")
                mean_fill = np.mean([m["fill_pct"] for m in fills])
                std_fill = np.std([m["fill_pct"] for m in fills])
                print(f"  MEAN: n={n} decay={decay:.4f} bias={bias} "
                      f"fill={mean_fill:.2f}% ±{std_fill:.2f}")
                new_data.append({
                    "n": n,
                    "decay": decay,
                    "bias": bias,
                    "mean_fill": round(mean_fill, 2),
                    "std_fill": round(std_fill, 2),
                    "runs": fills,
                })

    results["new_data"] = new_data
    results["elapsed_seconds"] = round(time.time() - t0, 1)
    return results


# --------------------------------------------------------------------------#
# Separability analysis
# --------------------------------------------------------------------------#

def separability_analysis(bias03_data, focal_data, new_data):
    """Test whether fill = C × n^α × decay^β × g(bias) is separable.

    For each (bias, n, decay), compute the ratio fill(bias)/fill(0.3).
    If the ratio is constant across (n, decay) for each bias, the
    modulation is separable.
    """
    # Build a combined dataset: (bias, n, decay) -> mean_fill
    all_fills = {}

    # bias=0.3 from fill_equilibrium.json
    for (n, decay), fill in bias03_data.items():
        all_fills[(0.3, n, decay)] = fill

    # bias=0.5 and 0.7 from focal_bias_ceiling_sweep.json (decay=0.002)
    for (bias, n, decay), fill in focal_data.items():
        key = (bias, n, decay)
        if key not in all_fills:
            all_fills[key] = fill

    # New data
    for nd in new_data:
        key = (nd["bias"], nd["n"], nd["decay"])
        all_fills[key] = nd["mean_fill"]

    # Compute ratios fill(bias)/fill(0.3) at matching (n, decay)
    ratios = {"0.5": [], "0.7": []}
    for bias in [0.5, 0.7]:
        for (b, n, decay), fill in all_fills.items():
            if b != bias:
                continue
            # Find matching bias=0.3 at same (n, decay)
            if (0.3, n, decay) in all_fills:
                fill03 = all_fills[(0.3, n, decay)]
                if fill03 > 0.5:  # avoid div-by-zero
                    ratio = fill / fill03
                    ratios[f"{bias}"].append({
                        "n": n,
                        "decay": decay,
                        "fill_bias": fill,
                        "fill_03": fill03,
                        "ratio": round(ratio, 4),
                    })

    # Also compute ratios for bias=0.9 from focal data
    ratios["0.9"] = []
    for (b, n, decay), fill in all_fills.items():
        if b != 0.9:
            continue
        if (0.3, n, decay) in all_fills:
            fill03 = all_fills[(0.3, n, decay)]
            if fill03 > 0.5:
                ratio = fill / fill03
                ratios["0.9"].append({
                    "n": n,
                    "decay": decay,
                    "fill_bias": fill,
                    "fill_03": fill03,
                    "ratio": round(ratio, 4),
                })

    # Summary: mean and CV of ratios per bias
    summary = {}
    for bias_str, rs in ratios.items():
        if rs:
            ratio_vals = [r["ratio"] for r in rs]
            mean_r = np.mean(ratio_vals)
            std_r = np.std(ratio_vals)
            cv = std_r / mean_r if mean_r > 0 else 0
            summary[bias_str] = {
                "n_points": len(rs),
                "mean_ratio": round(mean_r, 4),
                "std_ratio": round(std_r, 4),
                "cv": round(cv, 4),
                "ratios": rs,
            }

    return summary, all_fills


# --------------------------------------------------------------------------#
# Three-parameter power-law fit: fill = C × n^α × decay^β × bias^γ
# --------------------------------------------------------------------------#

def fit_three_param(all_fills):
    """Fit fill = C × n^α × decay^β × bias^γ via log-linear regression.

    all_fills: dict (bias, n, decay) -> fill
    """
    data = []
    for (bias, n, decay), fill in all_fills.items():
        if fill < 0.5 or fill >= 95.0:
            continue
        if bias <= 0:
            continue
        data.append((n, decay, bias, fill))

    if len(data) < 4:
        return {"error": "Not enough data points"}

    ns = np.array([d[0] for d in data], dtype=float)
    decays = np.array([d[1] for d in data], dtype=float)
    biases = np.array([d[2] for d in data], dtype=float)
    fills = np.array([d[3] for d in data], dtype=float)

    # log(fill) = log(C) + α × log(n) + β × log(decay) + γ × log(bias)
    log_n = np.log(ns)
    log_decay = np.log(decays)
    log_bias = np.log(biases)
    log_fill = np.log(fills)

    A = np.column_stack([np.ones(len(data)), log_n, log_decay, log_bias])
    coefs, _, _, _ = np.linalg.lstsq(A, log_fill, rcond=None)
    log_C, alpha, beta, gamma = coefs
    C = np.exp(log_C)

    preds = C * ns**alpha * decays**beta * biases**gamma
    ss_res = np.sum((fills - preds)**2)
    ss_tot = np.sum((fills - np.mean(fills))**2)
    r2 = 1.0 - ss_res / ss_tot

    # Per-bias R²
    per_bias = {}
    for b in [0.3, 0.5, 0.7, 0.9]:
        mask = biases == b
        if mask.sum() < 2:
            continue
        f_b = fills[mask]
        p_b = preds[mask]
        ss_res_b = np.sum((f_b - p_b)**2)
        ss_tot_b = np.sum((f_b - np.mean(f_b))**2)
        r2_b = 1.0 - ss_res_b / ss_tot_b if ss_tot_b > 0 else 0
        per_bias[f"bias_{b}"] = {
            "n_points": int(mask.sum()),
            "r2": round(r2_b, 4),
            "mean_abs_err": round(np.mean(np.abs(f_b - p_b)), 2),
        }

    # LOOCV
    errors = []
    for i in range(len(data)):
        train = data[:i] + data[i+1:]
        test = data[i]
        tr = np.array([d for d in train])
        tn = tr[:, 0].astype(float)
        td = tr[:, 1].astype(float)
        tb = tr[:, 2].astype(float)
        tf = tr[:, 3].astype(float)
        A_tr = np.column_stack([np.ones(len(tr)), np.log(tn),
                                np.log(td), np.log(tb)])
        c, _, _, _ = np.linalg.lstsq(A_tr, np.log(tf), rcond=None)
        pred = np.exp(c[0]) * test[0]**c[1] * test[1]**c[2] * test[2]**c[3]
        errors.append(abs(pred - test[3]))

    return {
        "C": round(C, 4),
        "alpha": round(alpha, 4),
        "beta": round(beta, 4),
        "gamma": round(gamma, 4),
        "r2": round(r2, 4),
        "formula": f"fill = {C:.4f} × n^{alpha:.4f} × decay^{beta:.4f} × bias^{gamma:.4f}",
        "n_points": len(data),
        "per_bias_r2": per_bias,
        "loocv_mean_abs_error": round(np.mean(errors), 2),
        "loocv_max_abs_error": round(max(errors), 2),
        "predictions": [
            {"n": int(d[0]), "decay": d[1], "bias": d[2],
             "actual": round(d[3], 2),
             "predicted": round(C * d[0]**alpha * d[1]**beta * d[2]**gamma, 2)}
            for d in data
        ],
    }


# --------------------------------------------------------------------------#
# Main
# --------------------------------------------------------------------------#

def main():
    t0 = time.time()
    print("=" * 80)
    print("BIAS MODULATION SWEEP — queued-topic #307")
    print("=" * 80)

    # Step 1: Load existing data
    print("\n--- Step 1: Load existing bias=0.3 data ---")
    bias03_data = load_bias03_data()
    print(f"  Loaded {len(bias03_data)} bias=0.3 data points")

    print("\n--- Step 2: Load focal_bias_ceiling_sweep data ---")
    focal_data = load_focal_bias_data()
    print(f"  Loaded {len(focal_data)} focal_bias data points (decay=0.002)")
    for (bias, n, decay), fill in sorted(focal_data.items()):
        print(f"    bias={bias} n={n} decay={decay}: fill={fill}%")

    # Step 3: Run new data
    print("\n--- Step 3: Run new bias=0.5 and 0.7 data ---")
    new_results = run_new_sweep()
    new_data = new_results["new_data"]
    print(f"\n  {len(new_data)} new data points")
    print(f"  Elapsed: {new_results['elapsed_seconds']:.1f}s")

    # Step 4: Separability analysis
    print("\n--- Step 4: Separability analysis ---")
    sep_summary, all_fills = separability_analysis(
        bias03_data, focal_data, new_data)
    for bias_str, s in sep_summary.items():
        print(f"\n  bias={bias_str}: {s['n_points']} points, "
              f"mean ratio={s['mean_ratio']:.4f}, "
              f"std={s['std_ratio']:.4f}, CV={s['cv']:.4f}")
        for r in s["ratios"]:
            print(f"    n={r['n']:>5} decay={r['decay']:.4f}: "
                  f"fill_bias={r['fill_bias']:.2f}% fill_03={r['fill_03']:.2f}% "
                  f"ratio={r['ratio']:.4f}")

    is_separable = all(
        s["cv"] < 0.05 for s in sep_summary.values() if s["n_points"] >= 2
    )
    print(f"\n  Separable (CV < 5% for all biases): {is_separable}")

    # Step 5: Three-parameter fit
    print("\n--- Step 5: Three-parameter fit fill = C × n^α × decay^β × bias^γ ---")
    # Build combined dataset
    combined = {}
    for (n, decay), fill in bias03_data.items():
        combined[(0.3, n, decay)] = fill
    for (bias, n, decay), fill in focal_data.items():
        key = (bias, n, decay)
        if key not in combined:
            combined[key] = fill
    for nd in new_data:
        key = (nd["bias"], nd["n"], nd["decay"])
        combined[key] = nd["mean_fill"]

    fit3 = fit_three_param(combined)
    print(f"  Formula: {fit3.get('formula', 'N/A')}")
    print(f"  R² = {fit3.get('r2', 'N/A')}")
    print(f"  LOOCV mean |err| = {fit3.get('loocv_mean_abs_error', 'N/A')}%")
    print(f"  LOOCV max  |err| = {fit3.get('loocv_max_abs_error', 'N/A')}%")
    print(f"\n  Per-bias R²:")
    for bk, bv in fit3.get("per_bias_r2", {}).items():
        print(f"    {bk}: R²={bv['r2']}, mean|err|={bv['mean_abs_err']}%, "
              f"n={bv['n_points']}")
    print(f"\n  Predictions vs actuals:")
    print(f"  {'n':>6}  {'decay':>8}  {'bias':>6}  {'actual':>8}  {'pred':>8}  {'err':>6}")
    for p in fit3.get("predictions", []):
        err = p["predicted"] - p["actual"]
        print(f"  {p['n']:>6}  {p['decay']:>8.4f}  {p['bias']:>6.1f}  "
              f"{p['actual']:>8.2f}  {p['predicted']:>8.2f}  {err:>6.2f}")

    # Step 6: Determinism check
    print("\n--- Step 6: Determinism check ---")
    r1 = run_one(1000, 0.004, 0.5, 42)
    r2 = run_one(1000, 0.004, 0.5, 42)
    det_ok = r1["cells"] == r2["cells"]
    print(f"  Run 1: cells={r1['cells']} fill={r1['fill_pct']:.2f}%")
    print(f"  Run 2: cells={r2['cells']} fill={r2['fill_pct']:.2f}%")
    print(f"  Deterministic: {det_ok}")

    # Save results
    elapsed = time.time() - t0
    output = {
        "description": "Bias modulation sweep — queued-topic #307",
        "date": "2026-12-02",
        "grid": GRID,
        "jitter": JITTER,
        "seeds": SEEDS,
        "new_biases": NEW_BIASES,
        "new_n_values": NEW_N_VALUES,
        "new_decays": NEW_DECAYS,
        "new_data": new_data,
        "separability": {
            "is_separable": is_separable,
            "summary": sep_summary,
        },
        "three_param_fit": fit3,
        "determinism": {
            "run1_cells": r1["cells"],
            "run2_cells": r2["cells"],
            "deterministic": det_ok,
        },
        "elapsed_seconds": round(elapsed, 1),
    }

    out_path = os.path.join(SIM14_DIR, "output", "bias_modulation_sweep.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)
    print(f"\n\nSaved to {out_path}")
    print(f"Total elapsed: {elapsed:.1f}s")

    return output, elapsed


if __name__ == "__main__":
    main()
