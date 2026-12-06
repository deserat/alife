"""
Hybrid exogenous+endogenous signal test (#296)

Session 118 found endogenous attraction produces PARTIAL composition (cf=0.70,
stable 3/4 at decay=0.004) but leaks the 1-seed control (2/4). The focal bias
produces PERFECT composition (cf=1.0, stable 4/4) with no leak (0/4). Can a
hybrid — focal bias for the coarse spatial reference + endogenous attraction
for fine-grained aggregation within each region — improve on either alone?

Four conditions (all with curvature ON, no boundary, n=2500):
  1. Focal bias (exogenous) — the known-working baseline (cf=1.0)
  2. Endogenous attraction — partial (cf=0.70, leaks 1-seed 2/4)
  3. Focal+attraction hybrid — focal when outside own region, attraction inside
  4. Focal bias (no curvature) — the permissive-only baseline (cf=1.0, no H7)

Four decay values (0.004, 0.008, 0.012, 0.016) × 4 seeds × {2, 1} = 128 runs.

Prediction:
  - If hybrid > focal (cf > 1.0 is impossible, so: more stable, or
    better H7, or same cf with denser structures) → the endogenous
    attraction adds value beyond the exogenous reference.
  - If hybrid ≈ focal → the exogenous reference alone is sufficient;
    the endogenous attraction is redundant within the focal-bias region.
  - If hybrid < focal → the endogenous attraction re-introduces the
    multi-center fragmentation (lc > 1) even within the focal-bias-guided
    region — the hybrid is worse than either component.

Key metrics: cf, stable, l2_crossed, crossed_h7, late_mean_lc/rc, 1-seed leak.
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

GRID = 160
N_TERMITES = 2500
JITTER = 10.0
SEEDS = [42, 123, 256, 999]
DECAYS = [0.004, 0.008, 0.012, 0.016]


def make_params(condition, decay):
    """Build params for one condition at one decay value."""
    p = I14.curvature_params(0.0)
    p["grid_size"] = GRID
    p["n_termites"] = N_TERMITES
    p["material_decay"] = decay
    p["home_jitter"] = JITTER
    p["jitter_mode"] = "per_step"
    p["direct_radius"] = 8

    # Curvature ON for conditions 1-3, OFF for condition 4.
    if condition == "focal_nocurve":
        p["curve_follow"] = 0.0
        p["deposit_prob_gain"] = 0.0
        p["excavate_prob_gain"] = 0.0
    else:
        p["curve_follow"] = S.CURVE_FOLLOW
        p["deposit_prob_gain"] = S.DEPOSIT_PROB_GAIN
        p["excavate_prob_gain"] = S.EXCAVATE_PROB_GAIN
        p["excavate_prob_base"] = S.EXCAVATE_PROB_BASE

    if condition == "focal":
        p["movement_bias"] = 0.3
        p["movement_mode"] = "focal"
    elif condition == "attraction":
        p["movement_bias"] = 0.0
        p["movement_mode"] = "attraction"
    elif condition == "focal_attraction":
        p["movement_bias"] = 0.0
        p["movement_mode"] = "focal_attraction"
        p["hybrid_threshold"] = 0.05
    elif condition == "focal_nocurve":
        p["movement_bias"] = 0.3
        p["movement_mode"] = "focal"
    else:
        raise ValueError(f"Unknown condition: {condition}")

    return p


def measure(condition, decay, seed, n_seeds=2):
    """Run one simulation and return fill + composition metrics."""
    p = make_params(condition, decay)
    r = I14.run_two_region_hetero(p, seed=seed, n_seeds=n_seeds, mode="hetero")
    s = r["summary"]
    cells = s["final_n_structure_cells"]
    fill_pct = 100.0 * cells / (GRID * GRID)
    return {
        "cells": cells,
        "fill_pct": round(fill_pct, 2),
        "l2_crossed": s["l2_crossed"],
        "l2_outcome": s["l2_outcome"],
        "l2_stable": s["l2_stable"],
        "crossed_h7": s["crossed_h7"],
        "coexist_frac": round(s.get("l2_coexist_frac", 0.0), 4),
        "late_mean_lc": round(s.get("l2_late_mean_lc", 0.0), 2),
        "late_mean_rc": round(s.get("l2_late_mean_rc", 0.0), 2),
        "id0_total": round(s.get("id0_total", 0.0), 1),
        "id1_total": round(s.get("id1_total", 0.0), 1),
    }


def run_condition_decay(condition, decay):
    """Run one condition at one decay: 4 seeds × {2, 1}."""
    for n_seeds in [2, 1]:
        ns_label = "2_seed" if n_seeds == 2 else "1_seed"
        runs = []
        for sd in SEEDS:
            m = measure(condition, decay, sd, n_seeds=n_seeds)
            runs.append(m)
            print(f"      s={sd}: fill={m['fill_pct']:7.2f}%  "
                  f"h7={m['crossed_h7']!s:5s}  l2={m['l2_crossed']!s:5s}  "
                  f"stable={m['l2_stable']!s:5s}  cf={m['coexist_frac']:.4f}  "
                  f"outcome={m['l2_outcome']:10s}  "
                  f"lc={m['late_mean_lc']:.1f} rc={m['late_mean_rc']:.1f}")

        mean_fill = np.mean([m["fill_pct"] for m in runs])
        mean_cf = np.mean([m["coexist_frac"] for m in runs])
        stable_n = sum(1 for m in runs if m["l2_stable"])
        coexist_n = sum(1 for m in runs if m["l2_outcome"] == "coexist")
        h7_n = sum(1 for m in runs if m["crossed_h7"])
        l2_n = sum(1 for m in runs if m["l2_crossed"])
        mean_lc = np.mean([m["late_mean_lc"] for m in runs])
        mean_rc = np.mean([m["late_mean_rc"] for m in runs])

        print(f"      MEAN: fill={mean_fill:.2f}%  cf={mean_cf:.4f}  "
              f"stable={stable_n}/4  coexist={coexist_n}/4  "
              f"h7={h7_n}/4  l2={l2_n}/4  "
              f"lc={mean_lc:.1f} rc={mean_rc:.1f}")

        yield ns_label, {
            "runs": runs,
            "mean_fill": round(mean_fill, 2),
            "mean_cf": round(mean_cf, 4),
            "stable_count": stable_n,
            "coexist_count": coexist_n,
            "h7_count": h7_n,
            "l2_count": l2_n,
            "mean_lc": round(mean_lc, 2),
            "mean_rc": round(mean_rc, 2),
        }


def run_test():
    t0 = time.time()
    conditions_list = ["focal", "attraction", "focal_attraction", "focal_nocurve"]
    labels = {
        "focal": "Focal bias (exogenous, curvature ON)",
        "attraction": "Endogenous attraction (curvature ON)",
        "focal_attraction": "Focal+attraction hybrid (curvature ON)",
        "focal_nocurve": "Focal bias (exogenous, curvature OFF)",
    }

    results = {
        "description": "Hybrid exogenous+endogenous signal test "
                       "(queued-topic #296)",
        "grid": GRID,
        "n_termites": N_TERMITES,
        "decays": DECAYS,
        "jitter": JITTER,
        "seeds": SEEDS,
        "inh_gain": 0.0,
        "date": "2026-12-06",
        "design": "4 conditions × 4 decays × 4 seeds × {2,1} = 128 runs",
        "prediction": "If hybrid ≈ focal → endogenous attraction is "
                      "redundant within the focal region. If hybrid < focal "
                      "→ attraction re-introduces multi-center fragmentation.",
    }

    print("=" * 80)
    print("HYBRID SIGNAL TEST — queued-topic #296")
    print("=" * 80)
    print(f"Grid: {GRID}×{GRID}  n={N_TERMITES}  jitter={JITTER}  "
          f"inh_gain=0  seeds={SEEDS}")
    print(f"Decays: {DECAYS}")
    print(f"Design: 4 conditions × 4 decays × 4 seeds × {{2,1}} = 128 runs")
    print()

    all_conditions = []
    for cond_name in conditions_list:
        print(f"\n{'='*70}")
        print(f"Condition: {cond_name} — {labels[cond_name]}")
        print(f"{'='*70}")
        cond_data = {"label": cond_name, "description": labels[cond_name],
                     "decays": []}
        for decay in DECAYS:
            print(f"\n  --- decay={decay} ---")
            decay_data = {"decay": decay}
            for ns_label, data in run_condition_decay(cond_name, decay):
                decay_data[ns_label] = data
            cond_data["decays"].append(decay_data)

        all_conditions.append(cond_data)

    results["conditions"] = all_conditions

    # Summary table
    print("\n\n" + "=" * 80)
    print("OVERALL SUMMARY — 2-seed results")
    print("=" * 80)
    print(f"\n{'Condition':35s} {'Decay':>8s} {'Fill':>8s} {'CF':>8s} "
          f"{'Stable':>8s} {'Coexist':>8s} {'H7':>6s} {'L2':>6s} "
          f"{'LC':>6s} {'RC':>6s}")
    print("-" * 110)
    for cond in all_conditions:
        for dd in cond["decays"]:
            d = dd["2_seed"]
            print(f"  {cond['label']:33s} {dd['decay']:8.3f} "
                  f"{d['mean_fill']:7.2f}% {d['mean_cf']:8.4f} "
                  f"{d['stable_count']:7d}/4 {d['coexist_count']:7d}/4 "
                  f"{d['h7_count']:5d}/4 {d['l2_count']:5d}/4 "
                  f"{d['mean_lc']:5.1f} {d['mean_rc']:5.1f}")

    # 1-seed leak summary
    print("\n\n" + "=" * 80)
    print("1-SEED LEAK SUMMARY — does the hybrid leak the structural guarantee?")
    print("=" * 80)
    print(f"\n{'Condition':35s} {'Decay':>8s} {'L2(1s)':>8s} {'Stable(1s)':>12s} "
          f"{'CF(1s)':>8s}")
    print("-" * 80)
    for cond in all_conditions:
        for dd in cond["decays"]:
            d = dd["1_seed"]
            print(f"  {cond['label']:33s} {dd['decay']:8.3f} "
                  f"{d['l2_count']:7d}/4 {d['stable_count']:11d}/4 "
                  f"{d['mean_cf']:8.4f}")

    # Analysis: focal vs hybrid
    print("\n\n" + "=" * 80)
    print("ANALYSIS — focal vs hybrid at each decay (2-seed)")
    print("=" * 80)

    focal = all_conditions[0]
    attr = all_conditions[1]
    hybrid = all_conditions[2]
    nocurve = all_conditions[3]

    for i, decay in enumerate(DECAYS):
        f = focal["decays"][i]["2_seed"]
        a = attr["decays"][i]["2_seed"]
        h = hybrid["decays"][i]["2_seed"]
        n = nocurve["decays"][i]["2_seed"]
        print(f"\n  decay={decay}:")
        print(f"    Focal (curve):      fill={f['mean_fill']:6.1f}%  "
              f"cf={f['mean_cf']:.4f}  stable={f['stable_count']}/4  "
              f"h7={f['h7_count']}/4  lc={f['mean_lc']:.1f}")
        print(f"    Attraction:         fill={a['mean_fill']:6.1f}%  "
              f"cf={a['mean_cf']:.4f}  stable={a['stable_count']}/4  "
              f"h7={a['h7_count']}/4  lc={a['mean_lc']:.1f}")
        print(f"    Hybrid:             fill={h['mean_fill']:6.1f}%  "
              f"cf={h['mean_cf']:.4f}  stable={h['stable_count']}/4  "
              f"h7={h['h7_count']}/4  lc={h['mean_lc']:.1f}")
        print(f"    Focal (no curve):   fill={n['mean_fill']:6.1f}%  "
              f"cf={n['mean_cf']:.4f}  stable={n['stable_count']}/4  "
              f"h7={n['h7_count']}/4  lc={n['mean_lc']:.1f}")

    # Verdict
    hybrid_better = any(
        hybrid["decays"][i]["2_seed"]["mean_cf"] > focal["decays"][i]["2_seed"]["mean_cf"]
        for i in range(len(DECAYS))
    )
    hybrid_same_cf = all(
        abs(hybrid["decays"][i]["2_seed"]["mean_cf"] - focal["decays"][i]["2_seed"]["mean_cf"]) < 0.01
        for i in range(len(DECAYS))
    )
    hybrid_lc_gt1 = any(
        hybrid["decays"][i]["2_seed"]["mean_lc"] > 1.5
        for i in range(len(DECAYS))
    )
    hybrid_leak = any(
        hybrid["decays"][i]["1_seed"]["l2_count"] > 0
        for i in range(len(DECAYS))
    )

    print("\n  VERDICT:")
    best_hybrid_cf = max(hybrid["decays"][i]["2_seed"]["mean_cf"] for i in range(len(DECAYS)))
    best_hybrid_stable = max(hybrid["decays"][i]["2_seed"]["stable_count"] for i in range(len(DECAYS)))
    best_focal_cf = max(focal["decays"][i]["2_seed"]["mean_cf"] for i in range(len(DECAYS)))
    best_focal_stable = max(focal["decays"][i]["2_seed"]["stable_count"] for i in range(len(DECAYS)))
    print(f"    Best hybrid: cf={best_hybrid_cf:.4f}  stable={best_hybrid_stable}/4")
    print(f"    Best focal:  cf={best_focal_cf:.4f}  stable={best_focal_stable}/4")
    if hybrid_lc_gt1:
        print("    The hybrid RE-INTRODUCES multi-center fragmentation (lc > 1.5)")
        print("    — the endogenous attraction creates multiple aggregation")
        print("    centers even within the focal-bias-guided region.")
    elif hybrid_same_cf:
        print("    The hybrid ≈ focal — the endogenous attraction is redundant")
        print("    within the focal-bias region. The exogenous reference alone")
        print("    is sufficient for composition.")
    elif hybrid_better:
        print("    The hybrid IMPROVES on focal — the endogenous attraction")
        print("    adds value beyond the exogenous reference.")
    else:
        print("    The hybrid is WORSE than focal — cf lower or stable lower.")

    if hybrid_leak:
        print("    WARNING: the hybrid leaks the 1-seed structural guarantee")
        print("    — the endogenous attraction breaks the exogenous guarantee.")
    else:
        print("    The hybrid does NOT leak the 1-seed structural guarantee")

    elapsed = time.time() - t0
    results["elapsed_seconds"] = round(elapsed, 1)
    print(f"\n\nElapsed: {elapsed:.1f}s ({elapsed/60:.1f}m)")

    out_path = os.path.join(SIM14_DIR, "output", "hybrid_signal_test.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"Saved to {out_path}")

    return results, elapsed


if __name__ == "__main__":
    run_test()
