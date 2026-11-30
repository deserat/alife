"""
Net deposit rate — does the per-termite net rate cross zero at the 30th ceiling?

Queued-topic #310, #311. Session 124 found the self-consistent formula fails
because it models deposit only (p_dep ≥ p_base), but the curvature channel has
deposit AND excavate — the net rate can drop below p_base. The 74th mechanism:
the effective deposit rate drops below p_base at fill > ~42%.

This script measures per-step deposit, excavate, and pickup rates in the
late window (steady state) at different fill levels (via varying n), and
tests whether the per-termite net deposit rate (deposits − excavations −
pickups) / n drops to zero at the ~42% fill ceiling (the 30th mechanism).

The total net rate scales with n (more termites → more total deposits).
The per-termite net rate is the quantity that should decrease with fill:
at low fill each termite contributes net growth; at high fill the curvature
channel's excavate-at-convexity rule cancels most of the deposit, and the
per-termite net rate drops toward zero.

If the per-termite net rate crosses zero at ~42% fill, the 30th and 74th
mechanisms are the same phenomenon: the persistence ceiling is where the
curvature channel's per-termite net deposit rate goes to zero (each termite
deposits and excavates at equal rates — no net growth).

METHODOLOGY:
  - No boundary (mode="hetero", g=0, focal bias=0.3) — isolates the curvature
    channel's deposit/excavate balance from the boundary's suppression.
  - Vary n (500–5000) to span fill levels from ~10% to ~50%.
  - Extract deposits/excavations/pickups per sample interval from history.
  - Late window = last 20% of samples (steady state).
  - Per-termite net rate = (deposits − excavations − pickups) / (n × sample).
  - Per-cell net rate = (deposits − excavations − pickups) / (n_cells × sample).
  - The decay balance: net_total × pellet = decay × total_material at equilibrium.

DETERMINISM: run twice, diff the JSON.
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
SAMPLE = 10
SEEDS = [42, 123, 256, 999]

# n values spanning ~10% to ~50% fill at decay=0.002
N_VALUES = [500, 1000, 1500, 2000, 2500, 3000, 3500, 4000, 5000]
DECAY = 0.002


# --------------------------------------------------------------------------#
# Run and extract rates
# --------------------------------------------------------------------------#

def make_params(n_termites):
    """No boundary (hetero, g=0), with focal bias — isolates curvature channel."""
    p = I14.curvature_params(0.0)
    p["grid_size"] = GRID
    p["n_termites"] = n_termites
    p["material_decay"] = DECAY
    p["movement_bias"] = 0.3
    p["home_jitter"] = JITTER
    p["jitter_mode"] = "per_step"
    p["sample_every"] = SAMPLE
    return p


def run_one(n, seed):
    """Run one simulation and extract late-window rates.

    Returns dict with per-step rates (total and per-termite) and per-sample history.
    """
    p = make_params(n)
    r = I14.run_two_region_hetero(p, seed=seed, n_seeds=2, mode="hetero")
    hist = r["history"]
    s = r["summary"]

    cells = s["final_n_structure_cells"]
    fill_pct = 100.0 * cells / (GRID * GRID)

    # Extract per-sample rates.
    samples = []
    for rec in hist:
        total_mat = rec["total_material"]
        n_cells = rec["n_structure_cells"]
        deps = rec.get("deposits_this_window", 0)
        excs = rec.get("excavations_this_window", 0)
        picks = rec.get("pickups_this_window", 0)
        fill_frac = n_cells / (GRID * GRID) if GRID > 0 else 0.0
        samples.append({
            "step": rec["step"],
            "total_material": total_mat,
            "n_cells": n_cells,
            "fill_pct": 100.0 * fill_frac,
            "deposits_per_step": deps / SAMPLE,
            "excavations_per_step": excs / SAMPLE,
            "pickups_per_step": picks / SAMPLE,
            "net_per_step": (deps - excs - picks) / SAMPLE,
            "net_per_termite": (deps - excs - picks) / (n * SAMPLE),
            "net_per_cell": (deps - excs - picks) / (max(n_cells, 1) * SAMPLE),
            "decay_per_step": DECAY * total_mat / SAMPLE,
        })

    # Late window = last 20% of samples.
    n_samples = len(samples)
    late_start = int(n_samples * 0.8)
    late = samples[late_start:]

    late_dep = np.mean([s["deposits_per_step"] for s in late]) if late else 0.0
    late_exc = np.mean([s["excavations_per_step"] for s in late]) if late else 0.0
    late_pick = np.mean([s["pickups_per_step"] for s in late]) if late else 0.0
    late_net = np.mean([s["net_per_step"] for s in late]) if late else 0.0
    late_net_pt = np.mean([s["net_per_termite"] for s in late]) if late else 0.0
    late_net_pc = np.mean([s["net_per_cell"] for s in late]) if late else 0.0
    late_decay = np.mean([s["decay_per_step"] for s in late]) if late else 0.0
    late_fill = np.mean([s["fill_pct"] for s in late]) if late else 0.0
    late_total = np.mean([s["total_material"] for s in late]) if late else 0.0
    late_cells = np.mean([s["n_cells"] for s in late]) if late else 0.0

    return {
        "n": n,
        "seed": seed,
        "fill_pct": round(fill_pct, 2),
        "late_fill_pct": round(late_fill, 2),
        "late_deposits_per_step": round(late_dep, 2),
        "late_excavations_per_step": round(late_exc, 2),
        "late_pickups_per_step": round(late_pick, 2),
        "late_net_per_step": round(late_net, 2),
        "late_net_per_termite": round(late_net_pt, 6),
        "late_net_per_cell": round(late_net_pc, 6),
        "late_decay_per_step": round(late_decay, 2),
        "late_total_material": round(late_total, 1),
        "late_n_cells": round(late_cells, 1),
        "h7": s["crossed_h7"],
        "l2_crossed": s["l2_crossed"],
        "samples": samples,
    }


# --------------------------------------------------------------------------#
# Self-test: synthetic cases + actual runs
# --------------------------------------------------------------------------#

def selftest():
    """Verify the rate extraction logic with synthetic data and actual runs."""
    print("\n=== SELF-TEST ===\n")

    # Test 1: arithmetic — net = (deps - excs - picks) / (n * sample)
    deps, excs, picks, sample, n = 10, 2, 1, 10, 500
    net_pt = (deps - excs - picks) / (n * sample)
    assert abs(net_pt - 7 / 5000) < 1e-10, f"Expected {7/5000}, got {net_pt}"
    print(f"  Test 1 (arithmetic): net_per_termite = ({deps} - {excs} - {picks}) / ({n} × {sample}) = {net_pt:.6f} ✓")

    # Test 2: equilibrium — net × pellet = decay × total
    total_mat = 5000.0
    expected_decay = DECAY * total_mat / SAMPLE
    assert abs(expected_decay - 1.0) < 0.01
    print(f"  Test 2 (equilibrium): decay_per_step = {DECAY} × {total_mat} / {SAMPLE} = {expected_decay:.1f} ✓")

    # Test 3: actual run at n=500 (low fill) — per-termite net > 0
    print("\n  Test 3: actual run at n=500 (low fill)...")
    r_low = run_one(500, 42)
    print(f"    fill={r_low['fill_pct']}%, net_pt={r_low['late_net_per_termite']:.6f}, "
          f"net_pc={r_low['late_net_per_cell']:.6f}")
    assert r_low["late_net_per_termite"] > 0, "Low fill: per-termite net should be > 0"
    print("    net_per_termite > 0 ✓")

    # Test 4: actual run at n=5000 (high fill) — excavation fraction should be HIGHER
    print("\n  Test 4: actual run at n=5000 (high fill)...")
    r_high = run_one(5000, 42)
    exc_frac_low = r_low["late_excavations_per_step"] / max(r_low["late_deposits_per_step"], 0.001)
    exc_frac_high = r_high["late_excavations_per_step"] / max(r_high["late_deposits_per_step"], 0.001)
    print(f"    fill={r_high['fill_pct']}%, exc_frac={exc_frac_high:.4f} (low fill: {exc_frac_low:.4f})")
    assert exc_frac_high >= exc_frac_low, \
        f"High fill exc_frac ({exc_frac_high:.4f}) should be ≥ low fill ({exc_frac_low:.4f})"
    print(f"    exc_frac at high fill ({exc_frac_high:.4f}) ≥ low fill ({exc_frac_low:.4f}) ✓")

    # Test 5: per-termite net rate should be positive (structure still growing at equilibrium)
    print(f"\n  Test 5: per-termite net at high fill = {r_high['late_net_per_termite']:.6f}")
    assert r_high["late_net_per_termite"] > 0, "Even at high fill, net should be > 0 (balancing decay)"
    print("    Still positive (balancing decay) ✓")

    print("\n=== ALL SELF-TESTS PASSED ===\n")
    return True


# --------------------------------------------------------------------------#
# Main
# --------------------------------------------------------------------------#

def main():
    t0 = time.time()
    print("=" * 80)
    print("NET DEPOSIT RATE — queued-topic #310, #311")
    print("Does the per-termite net rate cross zero at the 30th ceiling (~42% fill)?")
    print("=" * 80)

    # Self-test
    selftest()

    # Run sweep
    print("\n--- Running sweep ---")
    results = []
    for n in N_VALUES:
        for sd in SEEDS:
            r = run_one(n, sd)
            results.append(r)
            print(f"  n={n:>5} s={sd}: fill={r['fill_pct']:>5.1f}%  "
                  f"net_pt={r['late_net_per_termite']:.6f}  "
                  f"net_pc={r['late_net_per_cell']:.6f}  "
                  f"dep={r['late_deposits_per_step']:>6.1f}  "
                  f"exc={r['late_excavations_per_step']:>6.1f}  "
                  f"pick={r['late_pickups_per_step']:>6.1f}")

    # Aggregate by n
    print("\n--- Aggregated by n ---")
    agg = {}
    for n in N_VALUES:
        ns_results = [r for r in results if r["n"] == n]
        mean_fill = np.mean([r["fill_pct"] for r in ns_results])
        mean_dep = np.mean([r["late_deposits_per_step"] for r in ns_results])
        mean_exc = np.mean([r["late_excavations_per_step"] for r in ns_results])
        mean_pick = np.mean([r["late_pickups_per_step"] for r in ns_results])
        mean_net = np.mean([r["late_net_per_step"] for r in ns_results])
        mean_net_pt = np.mean([r["late_net_per_termite"] for r in ns_results])
        mean_net_pc = np.mean([r["late_net_per_cell"] for r in ns_results])
        mean_decay = np.mean([r["late_decay_per_step"] for r in ns_results])
        mean_late_fill = np.mean([r["late_fill_pct"] for r in ns_results])
        mean_cells = np.mean([r["late_n_cells"] for r in ns_results])
        agg[n] = {
            "n": n,
            "mean_fill_pct": round(mean_fill, 2),
            "mean_late_fill_pct": round(mean_late_fill, 2),
            "mean_deposits_per_step": round(mean_dep, 2),
            "mean_excavations_per_step": round(mean_exc, 2),
            "mean_pickups_per_step": round(mean_pick, 2),
            "mean_net_per_step": round(mean_net, 2),
            "mean_net_per_termite": round(mean_net_pt, 8),
            "mean_net_per_cell": round(mean_net_pc, 8),
            "mean_decay_per_step": round(mean_decay, 2),
            "mean_n_cells": round(mean_cells, 1),
            "excavation_fraction": round(mean_exc / max(mean_dep, 0.001), 4),
            "pickup_fraction": round(mean_pick / max(mean_dep, 0.001), 4),
        }
        print(f"  n={n:>5}: fill={mean_fill:>5.1f}%  "
              f"net_pt={mean_net_pt:.6f}  "
              f"net_pc={mean_net_pc:.6f}  "
              f"exc_frac={mean_exc/max(mean_dep,0.001):.3f}  "
              f"pick_frac={mean_pick/max(mean_dep,0.001):.3f}")

    # Analyze: does per-termite net rate cross zero?
    print("\n--- Per-termite net rate analysis ---")
    fills = [agg[n]["mean_late_fill_pct"] for n in N_VALUES]
    net_pts = [agg[n]["mean_net_per_termite"] for n in N_VALUES]
    exc_fracs = [agg[n]["excavation_fraction"] for n in N_VALUES]
    pick_fracs = [agg[n]["pickup_fraction"] for n in N_VALUES]

    # Is net_per_termite monotonic?
    net_pt_mono = all(net_pts[i] >= net_pts[i+1] for i in range(len(net_pts)-1)) or \
                  all(net_pts[i] <= net_pts[i+1] for i in range(len(net_pts)-1))
    print(f"  net_per_termite monotonic: {net_pt_mono}")
    if net_pt_mono:
        direction = "decreasing" if net_pts[0] > net_pts[-1] else "increasing"
        print(f"  Direction: {direction}")

    # Does net_per_termite cross zero?
    sign_changes_pt = []
    for i in range(len(net_pts) - 1):
        if net_pts[i] * net_pts[i+1] < 0:
            f1, f2 = fills[i], fills[i+1]
            v1, v2 = net_pts[i], net_pts[i+1]
            zero_fill = f1 + (f2 - f1) * (-v1) / (v2 - v1)
            sign_changes_pt.append({
                "fill_at_crossing": round(zero_fill, 2),
                "n_low": N_VALUES[i], "n_high": N_VALUES[i+1],
                "val_low": net_pts[i], "val_high": net_pts[i+1],
            })
    if sign_changes_pt:
        print(f"  net_per_termite crosses zero at fill ≈ {sign_changes_pt[0]['fill_at_crossing']}%")
    else:
        print("  net_per_termite does NOT cross zero — all positive")
        print(f"  Range: {min(net_pts):.6f} to {max(net_pts):.6f}")
        print(f"  Ratio (max/min): {max(net_pts)/min(net_pts):.2f}")

    # Excavation fraction analysis
    print(f"\n--- Excavation fraction (exc/deposits) ---")
    print(f"  Range: {min(exc_fracs):.3f} to {max(exc_fracs):.3f}")
    exc_mono = all(exc_fracs[i] <= exc_fracs[i+1] for i in range(len(exc_fracs)-1)) or \
               all(exc_fracs[i] >= exc_fracs[i+1] for i in range(len(exc_fracs)-1))
    print(f"  Monotonic: {exc_mono}")
    if exc_mono and exc_fracs[0] < exc_fracs[-1]:
        print("  Increasing with fill — more excavation at higher fill")

    # Does excavation + pickup fraction approach 1.0 at the ceiling?
    removal_fracs = [exc_fracs[i] + pick_fracs[i] for i in range(len(N_VALUES))]
    print(f"\n--- Total removal fraction ((exc+pick)/deposits) ---")
    for i, n in enumerate(N_VALUES):
        print(f"  n={n:>5}: fill={fills[i]:>5.1f}%  removal_frac={removal_fracs[i]:.3f}")

    # Compare with 30th ceiling (~42% fill)
    ceiling_fill = 42.0
    print(f"\n  30th ceiling: ~{ceiling_fill}% fill")

    # Find the n closest to the ceiling
    closest_idx = min(range(len(fills)), key=lambda i: abs(fills[i] - ceiling_fill))
    print(f"  Closest n: {N_VALUES[closest_idx]} (fill={fills[closest_idx]:.1f}%)")
    print(f"  At ceiling: net_pt={net_pts[closest_idx]:.6f}, exc_frac={exc_fracs[closest_idx]:.3f}")

    # Determinism check
    print("\n--- Determinism check ---")
    r1 = run_one(2500, 42)
    r2 = run_one(2500, 42)
    det_ok = (r1["late_net_per_termite"] == r2["late_net_per_termite"] and
              r1["fill_pct"] == r2["fill_pct"])
    print(f"  Run 1: net_pt={r1['late_net_per_termite']}, fill={r1['fill_pct']}%")
    print(f"  Run 2: net_pt={r2['late_net_per_termite']}, fill={r2['fill_pct']}%")
    print(f"  Deterministic: {det_ok}")

    # Save results
    elapsed = time.time() - t0
    output = {
        "description": "Net deposit rate — per-termite net rate vs fill level",
        "date": "2026-11-30",
        "queued_topics": [310, 311],
        "grid": GRID,
        "decay": DECAY,
        "jitter": JITTER,
        "seeds": SEEDS,
        "sample_every": SAMPLE,
        "n_values": N_VALUES,
        "ceiling_fill": ceiling_fill,
        "aggregated": {str(n): agg[n] for n in N_VALUES},
        "sign_changes_net_pt": sign_changes_pt,
        "net_pt_monotonic": net_pt_mono,
        "excavation_fraction_range": [min(exc_fracs), max(exc_fracs)],
        "removal_fraction_at_ceiling": removal_fracs[closest_idx],
        "per_run": [
            {
                "n": r["n"],
                "seed": r["seed"],
                "fill_pct": r["fill_pct"],
                "late_fill_pct": r["late_fill_pct"],
                "late_net_per_termite": r["late_net_per_termite"],
                "late_net_per_cell": r["late_net_per_cell"],
                "late_deposits_per_step": r["late_deposits_per_step"],
                "late_excavations_per_step": r["late_excavations_per_step"],
                "late_pickups_per_step": r["late_pickups_per_step"],
                "late_net_per_step": r["late_net_per_step"],
                "late_decay_per_step": r["late_decay_per_step"],
                "h7": r["h7"],
                "l2_crossed": r["l2_crossed"],
            }
            for r in results
        ],
        "determinism": {
            "run1_net_pt": r1["late_net_per_termite"],
            "run2_net_pt": r2["late_net_per_termite"],
            "run1_fill": r1["fill_pct"],
            "run2_fill": r2["fill_pct"],
            "deterministic": det_ok,
        },
        "elapsed_seconds": round(elapsed, 1),
    }

    out_path = os.path.join(SIM14_DIR, "output", "net_deposit_rate.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)
    print(f"\n\nSaved to {out_path}")
    print(f"Elapsed: {elapsed:.1f}s")

    return output, elapsed


if __name__ == "__main__":
    main()
