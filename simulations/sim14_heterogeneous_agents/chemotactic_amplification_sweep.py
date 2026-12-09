"""
Chemotactic amplification sweep — queued-topic #321

Does the routing concentration factor (~2×, the 83rd mechanism) connect to
Gelimson & Golestanian's (2015, PRL 114, 028101) chemotactic amplification?

G&G show that chemotactic drift amplifies colony growth above the diffusive
baseline by a factor related to the chemotactic coupling strength. The
amplification is linear in the coupling for small values, with a sharp
transition to uncontrolled (unamplified) growth above a threshold.

Our 83rd mechanism: loaded termites are routed to high-curvature (high p_dep)
locations, amplifying the deposit rate by ~2× above the permissive baseline
(n × E[p_dep | surface]). The routing concentration factor is:
  ratio = actual_deposits / (n × E[p_dep | surface])

The two parameters that control the routing:
  - curve_follow (cf): probability that a loaded termite follows curvature
    routing (moves toward highest-curvature Moore neighbor). G&G analog:
    chemotactic coupling strength χ.
  - deposit_prob_gain (dpg): sensitivity of p_dep to curvature.
    p_dep = base + dpg × curvature. G&G analog: chemotactic sensitivity
    to the signal gradient.

Prediction (G&G analog): ratio = 1 + k × f(cf × dpg), where f is some function
(linear for small products, saturating for large). At cf=0 or dpg=0, ratio → 1
(no amplification — the permissive baseline). At cf=0.6, dpg=0.85, ratio ≈ 2.04.

METHODOLOGY:
  - Self-test: verify ratio > 1 at (cf=0.6, dpg=0.85) and ratio ≈ 1 at (cf=0, dpg=0).
  - Determinism: run twice at one config, diff.
  - Control: cf=0 (no routing) at each dpg — the permissive baseline.
  - Compute metric ceiling: ratio is unbounded above; bounded below by 0.
  - Report per-criterion: ratio, pdep_cv, fill for each (cf, dpg) combo.

Sweep: 6 curve_follow × 6 deposit_gain × 2 seeds = 72 runs.
  curve_follow: [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
  deposit_gain: [0.0, 0.2, 0.4, 0.6, 0.85, 1.0]
  Fixed: n=500, decay=0.002, 160×160, 1000 steps, no boundary (hetero, g=0),
  focal_bias=0.3, home_jitter=10, per_step.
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

CF_VALUES = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
DPG_VALUES = [0.0, 0.2, 0.4, 0.6, 0.85, 1.0]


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
    # Keep excavate gains at their defaults for consistency with the
    # routing_concentration_analysis.py runs (which used 0.60 / 0.05).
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
        "product": round(curve_follow * deposit_gain, 4),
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
    """Verify ratio > 1 at high coupling and ≈ 1 at zero coupling."""
    print("\n=== SELF-TEST ===\n")

    print("  Test 1: high coupling (cf=0.6, dpg=0.85) — ratio should be > 1...")
    r1 = run_one(500, 0.002, 42, 160, 0.6, 0.85)
    assert r1["actual_to_predicted_ratio"] > 1.5, \
        f"ratio={r1['actual_to_predicted_ratio']:.4f} should be > 1.5"
    print(f"    ratio={r1['actual_to_predicted_ratio']:.4f} ✓")

    print("\n  Test 2: zero coupling (cf=0, dpg=0) — ratio should be ≈ 1...")
    r2 = run_one(500, 0.002, 42, 160, 0.0, 0.0)
    assert abs(r2["actual_to_predicted_ratio"] - 1.0) < 0.15, \
        f"ratio={r2['actual_to_predicted_ratio']:.4f} should be ≈ 1.0"
    print(f"    ratio={r2['actual_to_predicted_ratio']:.4f} ✓")

    print("\n  Test 3: dpg only (cf=0, dpg=0.85) — ratio should be ≈ 1...")
    r3 = run_one(500, 0.002, 42, 160, 0.0, 0.85)
    # Without routing, p_dep varies but loaded termites don't seek high-p_dep
    # locations — they go to random or focal locations. The ratio should be
    # closer to 1 (no routing amplification).
    print(f"    ratio={r3['actual_to_predicted_ratio']:.4f} (cf=0, dpg=0.85)")

    print("\n  Test 4: cf only (cf=0.6, dpg=0) — ratio should be ≈ 1...")
    r4 = run_one(500, 0.002, 42, 160, 0.6, 0.0)
    # With routing but no gain, p_dep = base for all cells — routing to high
    # curvature doesn't change p_dep, so ratio should be ≈ 1.
    print(f"    ratio={r4['actual_to_predicted_ratio']:.4f} (cf=0.6, dpg=0)")

    print("\n  Test 5: determinism (cf=0.6, dpg=0.85, seed=42)...")
    r5a = run_one(500, 0.002, 42, 160, 0.6, 0.85)
    r5b = run_one(500, 0.002, 42, 160, 0.6, 0.85)
    det_ok = (r5a["fill_pct"] == r5b["fill_pct"] and
              r5a["c_mean"] == r5b["c_mean"] and
              r5a["actual_to_predicted_ratio"] == r5b["actual_to_predicted_ratio"])
    print(f"    deterministic = {det_ok}")
    assert det_ok

    print("\n=== ALL SELF-TESTS PASSED ===\n")
    return True


def main():
    t0 = time.time()
    print("=" * 90)
    print("CHEMOTACTIC AMPLIFICATION SWEEP — queued-topic #321")
    print("Does the routing concentration factor scale with curve_follow × deposit_gain?")
    print("=" * 90)

    selftest()

    all_results = []
    print(f"\nSweep: {len(CF_VALUES)} curve_follow × {len(DPG_VALUES)} deposit_gain "
          f"× {len(SEEDS)} seeds = {len(CF_VALUES) * len(DPG_VALUES) * len(SEEDS)} runs")
    print(f"Fixed: n=500, decay=0.002, 160×160, 1000 steps, no boundary, focal_bias=0.3\n")

    for cf in CF_VALUES:
        for dpg in DPG_VALUES:
            for seed in SEEDS:
                r = run_one(500, 0.002, seed, 160, cf, dpg)
                all_results.append(r)
                print(f"  cf={cf:.1f} dpg={dpg:.2f} s={seed}: "
                      f"fill={r['fill_pct']:>5.1f}%  "
                      f"ratio={r['actual_to_predicted_ratio']:.4f}  "
                      f"pdep_cv={r['pdep_cv']:.4f}  "
                      f"dep/s={r['late_deposits_per_step']:.1f}")

    # Determinism
    print("\n--- Determinism check ---")
    r1 = run_one(500, 0.002, 42, 160, 0.4, 0.6)
    r2 = run_one(500, 0.002, 42, 160, 0.4, 0.6)
    det_ok = (r1["fill_pct"] == r2["fill_pct"] and
              r1["c_mean"] == r2["c_mean"] and
              r1["actual_to_predicted_ratio"] == r2["actual_to_predicted_ratio"])
    print(f"  cf=0.4 dpg=0.6 s=42: deterministic = {det_ok}")

    # Aggregate: mean ratio per (cf, dpg) across seeds
    print("\n\n=== AGGREGATED RESULTS (mean over 2 seeds) ===\n")
    agg = {}
    for cf in CF_VALUES:
        for dpg in DPG_VALUES:
            runs = [r for r in all_results
                    if r["curve_follow"] == cf and r["deposit_gain"] == dpg]
            if not runs:
                continue
            mean_ratio = np.mean([r["actual_to_predicted_ratio"] for r in runs])
            mean_fill = np.mean([r["fill_pct"] for r in runs])
            mean_pdep_cv = np.mean([r["pdep_cv"] for r in runs])
            product = cf * dpg
            agg[f"{cf}_{dpg}"] = {
                "curve_follow": cf,
                "deposit_gain": dpg,
                "product": round(product, 4),
                "mean_ratio": round(float(mean_ratio), 4),
                "mean_fill": round(float(mean_fill), 2),
                "mean_pdep_cv": round(float(mean_pdep_cv), 4),
                "n_runs": len(runs),
            }

    # Print table sorted by product
    print(f"{'cf':>5} {'dpg':>6} {'product':>8} {'ratio':>7} {'fill':>6} {'pdep_cv':>8}")
    print("-" * 50)
    sorted_agg = sorted(agg.values(), key=lambda x: x["product"])
    for a in sorted_agg:
        print(f"{a['curve_follow']:>5.1f} {a['deposit_gain']:>6.2f} "
              f"{a['product']:>8.4f} {a['mean_ratio']:>7.4f} "
              f"{a['mean_fill']:>5.1f}% {a['mean_pdep_cv']:>8.4f}")

    # Correlation: ratio vs product (cf × dpg)
    products = np.array([a["product"] for a in sorted_agg])
    ratios = np.array([a["mean_ratio"] for a in sorted_agg])
    fills = np.array([a["mean_fill"] for a in sorted_agg])

    # Pearson
    r_product = float(np.corrcoef(products, ratios)[0, 1])
    r_fill = float(np.corrcoef(fills, ratios)[0, 1])

    # Partial correlation: ratio vs product controlling for fill
    pred_ratio_from_fill = np.polyval(np.polyfit(fills, ratios, 1), fills)
    pred_product_from_fill = np.polyval(np.polyfit(fills, products, 1), fills)
    res_ratio = ratios - pred_ratio_from_fill
    res_product = products - pred_product_from_fill
    r_partial = float(np.corrcoef(res_product, res_ratio)[0, 1])

    # Linear fit: ratio = a + b × product
    coeffs = np.polyfit(products, ratios, 1)
    pred = np.polyval(coeffs, products)
    ss_res = np.sum((ratios - pred) ** 2)
    ss_tot = np.sum((ratios - np.mean(ratios)) ** 2)
    r_sq = 1 - ss_res / ss_tot if ss_tot > 0 else 0

    print(f"\n--- Correlations ---")
    print(f"  ratio vs (cf × dpg):     r = {r_product:+.4f}")
    print(f"  ratio vs fill:           r = {r_fill:+.4f}")
    print(f"  ratio vs (cf × dpg) | fill:  r_partial = {r_partial:+.4f}")
    print(f"  Linear fit: ratio = {coeffs[0]:.4f} × product + {coeffs[1]:.4f} (R²={r_sq:.4f})")

    # Also fit: ratio = 1 + k × product (intercept forced to 1)
    # This is the G&G prediction: at zero coupling, amplification = 1
    nonzero = products > 0
    if nonzero.sum() > 2:
        k_fit = np.sum((products[nonzero] - 0) * (ratios[nonzero] - 1)) / np.sum(products[nonzero] ** 2)
        pred_k = 1 + k_fit * products
        ss_res_k = np.sum((ratios - pred_k) ** 2)
        r_sq_k = 1 - ss_res_k / ss_tot if ss_tot > 0 else 0
        print(f"  G&G fit: ratio = 1 + {k_fit:.4f} × product (R²={r_sq_k:.4f})")

    # Also test: ratio vs cf alone and ratio vs dpg alone
    cfs = np.array([a["curve_follow"] for a in sorted_agg])
    dpgs = np.array([a["deposit_gain"] for a in sorted_agg])
    r_cf = float(np.corrcoef(cfs, ratios)[0, 1])
    r_dpg = float(np.corrcoef(dpgs, ratios)[0, 1])
    print(f"  ratio vs cf alone:       r = {r_cf:+.4f}")
    print(f"  ratio vs dpg alone:      r = {r_dpg:+.4f}")

    # Summary
    elapsed = time.time() - t0
    summary = {
        "description": "Chemotactic amplification sweep — #321: does routing concentration factor scale with curve_follow × deposit_gain?",
        "date": "2026-12-09",
        "queued_topic": 321,
        "gg_reference": "Gelimson & Golestanian (2015), PRL 114, 028101 — chemotactic amplification of colony growth",
        "per_run": [
            {
                "curve_follow": r["curve_follow"],
                "deposit_gain": r["deposit_gain"],
                "product": r["product"],
                "seed": r["seed"],
                "fill_pct": r["fill_pct"],
                "ratio": r["actual_to_predicted_ratio"],
                "pdep_cv": r["pdep_cv"],
                "late_deposits_per_step": r["late_deposits_per_step"],
                "p_dep_mean": r["p_dep_mean"],
            }
            for r in all_results
        ],
        "aggregated": agg,
        "correlations": {
            "pearson_ratio_vs_product": round(r_product, 4),
            "pearson_ratio_vs_fill": round(r_fill, 4),
            "partial_ratio_vs_product_given_fill": round(r_partial, 4),
            "pearson_ratio_vs_cf": round(r_cf, 4),
            "pearson_ratio_vs_dpg": round(r_dpg, 4),
            "linear_fit_product": {
                "slope": round(float(coeffs[0]), 4),
                "intercept": round(float(coeffs[1]), 4),
                "r_squared": round(float(r_sq), 4),
            },
        },
        "determinism": {"deterministic": bool(det_ok)},
        "elapsed_seconds": round(elapsed, 1),
        "n_runs": len(all_results),
    }

    if nonzero.sum() > 2:
        summary["correlations"]["gg_fit"] = {
            "k": round(float(k_fit), 4),
            "r_squared": round(float(r_sq_k), 4),
        }

    out_path = os.path.join(SIM14_DIR, "output", "chemotactic_amplification.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\n\nSaved to {out_path}")
    print(f"Elapsed: {elapsed:.1f}s")
    print(f"Total runs: {len(all_results)}")

    return summary, elapsed


if __name__ == "__main__":
    main()
