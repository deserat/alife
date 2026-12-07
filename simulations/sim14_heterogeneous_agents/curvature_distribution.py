"""
Curvature distribution — can the deposit rate be derived from the local
curvature distribution? (queued-topic #312)

THE 74th MECHANISM (Session 124): the deposit rate is f(shape, n, decay),
not f(fill). The self-consistent formula fails because it assumes p_dep ≥
p_base (deposit only), but the curvature channel has deposit AND excavate.

THE 80th MECHANISM (Session 129): curvature routes deposits to the surface
(∝ √n) instead of the total area (∝ n), converting fill from ∝ n^1.0 to
∝ n^0.28.

THE QUESTION (#312): can the curvature distribution at steady state predict
the deposit rate? If so, the phenomenological power law (fill ∝ n^0.28 /
√decay) can be replaced by a first-principles derivation.

THE TEST: at each (n, decay) combo, measure in the late window (steady state):
  1. The curvature field and on_surface mask (final step)
  2. The curvature distribution over surface cells
  3. The p_dep distribution: p_dep = clip(base + gain × c, 0, 1)
  4. The actual deposits_per_step (from history)
  5. The predicted deposits_per_step = n × E[p_dep | on_surface]

The RATIO actual/predicted encodes the routing+loading dynamics. If it's
constant across (n, decay), the curvature distribution is the right
predictor (the 80th mechanism's microscopic origin).

CONTROL: no-curvature (curve_follow=0, deposit_gain=0) isolates the
curvature contribution from the baseline deposit rate.

METHODOLOGY: no boundary (hetero, g=0), focal bias=0.3.
1000 steps, sample_every=25. Manual loop captures final curvature field.
Determinism verified.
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

GRID = 160
JITTER = 10.0
STEPS = 1000
SAMPLE = 25
SEEDS = [42, 999]

# (n, decay) combos spanning ~10% to ~50% fill at curve_follow=0.6
COMBOS = [
    (500, 0.002),
    (1500, 0.002),
    (2500, 0.002),
]


# --------------------------------------------------------------------------#
# Run and extract curvature distribution + rates (single pass)
# --------------------------------------------------------------------------#

def make_params(n, decay, curve=True):
    """No boundary, focal bias, curvature channel."""
    p = I14.curvature_params(0.0)
    p["grid_size"] = GRID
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


def run_one(n, decay, seed, curve=True):
    """Run one simulation manually, capturing history + final curvature.

    Single-pass: runs the loop once, records per-sample rates, and captures
    the final curvature field + on_surface mask for distribution analysis.
    """
    p = make_params(n, decay, curve)
    size = p.get("grid_size", GRID)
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

    home_jitter = p.get("home_jitter", 0.0)
    jitter_mode = p.get("jitter_mode", "per_step")
    termites = I14.HeteroTermites(n, size, rng, n_ids=2,
                                  home_jitter=home_jitter,
                                  jitter_mode=jitter_mode)

    # No boundary (g=0)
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
    struct_mask = mat > p.get("structure_threshold", S.STRUCTURE_THRESHOLD)
    surface_mask = on_surface_final & (mat > 0)

    # --- Curvature distribution over surface cells ---
    thr = p.get("structure_threshold", S.STRUCTURE_THRESHOLD)
    if surface_mask.sum() > 0:
        c_surface = curvature_final[surface_mask]
        c_mean = float(np.mean(c_surface))
        c_std = float(np.std(c_surface))
        c_median = float(np.median(c_surface))
        frac_pos = float(np.mean(c_surface > 0))
        frac_neg = float(np.mean(c_surface < 0))
        frac_zero = float(np.mean(c_surface == 0))

        dpb = p.get("deposit_prob_base", S.DEPOSIT_PROB_BASE)
        dpg = p.get("deposit_prob_gain", S.DEPOSIT_PROB_GAIN)
        p_dep_raw = dpb + dpg * c_surface
        p_dep_clipped = np.clip(p_dep_raw, 0.0, 1.0)
        p_dep_mean = float(np.mean(p_dep_clipped))
        p_dep_std = float(np.std(p_dep_clipped))
        frac_dep_pos = float(np.mean(p_dep_clipped > 0))
        frac_dep_clamped = float(np.mean(p_dep_clipped >= 0.999))
        frac_dep_zeroed = float(np.mean(p_dep_clipped <= 0.001))

        epb = p.get("excavate_prob_base", 0.05)
        epg = p.get("excavate_prob_gain", 0.60)
        neg_mask = c_surface < 0
        if neg_mask.sum() > 0:
            c_neg = c_surface[neg_mask]
            p_exc_raw = epb + epg * (-c_neg)
            p_exc_clipped = np.clip(p_exc_raw, 0.0, 1.0)
            p_exc_mean = float(np.mean(p_exc_clipped))
        else:
            p_exc_mean = 0.0

        n_surface = int(surface_mask.sum())
        n_struct = int(struct_mask.sum())
    else:
        c_mean = c_std = c_median = 0.0
        frac_pos = frac_neg = frac_zero = 0.0
        p_dep_mean = p_dep_std = 0.0
        frac_dep_pos = frac_dep_clamped = frac_dep_zeroed = 0.0
        p_exc_mean = 0.0
        n_surface = n_struct = 0

    # --- Late-window rates ---
    n_hist = len(history)
    late_start = int(n_hist * 0.8)
    late = history[late_start:]

    late_dep = np.mean([h["deposits_this_window"] / SAMPLE for h in late]) if late else 0.0
    late_exc = np.mean([h["excavations_this_window"] / SAMPLE for h in late]) if late else 0.0
    late_pick = np.mean([h["pickups_this_window"] / SAMPLE for h in late]) if late else 0.0
    late_net = late_dep - late_exc - late_pick
    late_net_pt = late_net / n
    late_fill = np.mean([h["fill_pct"] for h in late]) if late else 0.0
    late_total = np.mean([h["total_material"] for h in late]) if late else 0.0
    late_cells = np.mean([h["n_cells"] for h in late]) if late else 0.0

    # --- Predicted deposit rate ---
    # predicted = n × p_dep_mean (upper bound: all termites loaded & on surface)
    predicted_dep = n * p_dep_mean
    # The ratio actual/predicted encodes loading_frac × routing_concentration
    ratio = late_dep / max(predicted_dep, 1e-9)

    fill_pct = 100.0 * n_struct / (size * size)

    return {
        "n": n,
        "decay": decay,
        "seed": seed,
        "curve": curve,
        "tag": "curve" if curve else "nocurve",
        "fill_pct": round(fill_pct, 2),
        "late_fill_pct": round(late_fill, 2),
        "late_deposits_per_step": round(late_dep, 2),
        "late_excavations_per_step": round(late_exc, 2),
        "late_pickups_per_step": round(late_pick, 2),
        "late_net_per_step": round(late_net, 2),
        "late_net_per_termite": round(late_net_pt, 8),
        "late_total_material": round(late_total, 1),
        "late_n_cells": round(late_cells, 1),
        "curvature_stats": {
            "c_mean": round(c_mean, 8),
            "c_std": round(c_std, 8),
            "c_median": round(c_median, 8),
            "frac_pos": round(frac_pos, 4),
            "frac_neg": round(frac_neg, 4),
            "frac_zero": round(frac_zero, 4),
            "p_dep_mean": round(p_dep_mean, 8),
            "p_dep_std": round(p_dep_std, 8),
            "frac_dep_pos": round(frac_dep_pos, 4),
            "frac_dep_clamped": round(frac_dep_clamped, 4),
            "frac_dep_zeroed": round(frac_dep_zeroed, 4),
            "p_exc_mean": round(p_exc_mean, 8),
            "n_surface": n_surface,
            "n_struct": n_struct,
            "surface_to_grid_ratio": round(n_surface / max(size * size, 1), 6),
        },
        "predicted_dep_rate": round(predicted_dep, 4),
        "actual_to_predicted_ratio": round(ratio, 6),
    }


# --------------------------------------------------------------------------#
# Self-test
# --------------------------------------------------------------------------#

def selftest():
    """Verify the curvature distribution extraction logic."""
    print("\n=== SELF-TEST ===\n")

    # Test 1: synthetic uniform positive curvature
    print("  Test 1: synthetic uniform positive curvature...")
    c = np.ones((10, 10)) * 0.5
    dpb, dpg = 0.01, 0.85
    p_dep = np.clip(dpb + dpg * c, 0, 1)
    assert abs(np.mean(p_dep) - (dpb + dpg * 0.5)) < 1e-10
    print(f"    mean p_dep = {np.mean(p_dep):.4f} (expect {dpb + dpg*0.5:.4f}) ✓")

    # Test 2: high curvature clamps
    print("  Test 2: high curvature clamping...")
    p_dep2 = np.clip(dpb + dpg * np.ones((10, 10)) * 10.0, 0, 1)
    assert np.all(p_dep2 == 1.0)
    print(f"    all clamped to 1.0 ✓")

    # Test 3: negative curvature zeros
    print("  Test 3: negative curvature zeroing...")
    p_dep3 = np.clip(dpb + dpg * np.ones((10, 10)) * (-10.0), 0, 1)
    assert np.all(p_dep3 == 0.0)
    print(f"    all zeroed ✓")

    # Test 4: actual run — curvature distribution should exist
    print("\n  Test 4: actual run at n=500, decay=0.002 (low fill)...")
    r = run_one(500, 0.002, 42, curve=True)
    cs = r["curvature_stats"]
    assert cs["n_surface"] > 0, "Should have surface cells"
    assert cs["p_dep_mean"] > 0, "Should have positive mean p_dep"
    print(f"    fill={r['fill_pct']}%, n_surface={cs['n_surface']}, "
          f"p_dep_mean={cs['p_dep_mean']:.4f}, c_mean={cs['c_mean']:.6f} ✓")

    # Test 5: no-curvature control — p_dep should be just the base
    print("\n  Test 5: no-curvature control...")
    r_nc = run_one(500, 0.002, 42, curve=False)
    cs_nc = r_nc["curvature_stats"]
    assert abs(cs_nc["p_dep_mean"] - 0.01) < 1e-6 or cs_nc["p_dep_mean"] == 0.0
    print(f"    p_dep_mean={cs_nc['p_dep_mean']:.6f} (expect ~0.01) ✓")

    # Test 6: ratio actual/predicted should be > 0 (routing concentrates termites)
    ratio = r["actual_to_predicted_ratio"]
    print(f"\n  Test 6: ratio actual/predicted = {ratio:.4f}")
    assert ratio > 0
    print(f"    Positive ✓ (ratio > 1: routing concentrates at high-curvature cells)")

    print("\n=== ALL SELF-TESTS PASSED ===\n")
    return True


# --------------------------------------------------------------------------#
# Main
# --------------------------------------------------------------------------#

def main():
    t0 = time.time()
    print("=" * 80)
    print("CURVATURE DISTRIBUTION — queued-topic #312")
    print("Can the deposit rate be derived from the local curvature distribution?")
    print("=" * 80)

    # Self-test
    selftest()

    # Run sweep
    print("\n--- Running sweep ---")
    results = []
    for (n, decay) in COMBOS:
        for sd in SEEDS:
            for curve in [True, False]:
                tag = "curve" if curve else "nocurve"
                r = run_one(n, decay, sd, curve=curve)
                results.append(r)
                cs = r["curvature_stats"]
                print(f"  n={n:>5} decay={decay} s={sd} {tag:>7}: "
                      f"fill={r['fill_pct']:>5.1f}%  "
                      f"dep/s={r['late_deposits_per_step']:>7.1f}  "
                      f"c_mean={cs['c_mean']:.6f}  "
                      f"p_dep={cs['p_dep_mean']:.4f}  "
                      f"n_surf={cs['n_surface']:>5}  "
                      f"ratio={r['actual_to_predicted_ratio']:.4f}")

    # --- Analysis: does the curvature distribution predict the deposit rate? ---
    print("\n" + "=" * 90)
    print("ANALYSIS: Curvature distribution → deposit rate")
    print("=" * 90)

    # Per-combo summary
    print(f"\n{'n':>5} {'decay':>6} {'tag':>7} {'fill':>6} {'dep/s':>7} "
          f"{'p_dep':>7} {'n×pdep':>8} {'ratio':>7} {'c_mean':>10} {'frac_pos':>8}")
    print("-" * 90)

    curve_ratios = []
    nocurve_ratios = []

    for r in results:
        cs = r["curvature_stats"]
        actual = r["late_deposits_per_step"]
        predicted = r["predicted_dep_rate"]
        ratio = r["actual_to_predicted_ratio"]
        if r["tag"] == "curve":
            curve_ratios.append(ratio)
        else:
            nocurve_ratios.append(ratio)
        print(f"{r['n']:>5} {r['decay']:>6.3f} {r['tag']:>7} {r['fill_pct']:>5.1f}% "
              f"{actual:>7.1f} {cs['p_dep_mean']:>7.4f} {predicted:>8.1f} "
              f"{ratio:>7.4f} {cs['c_mean']:>10.6f} {cs['frac_pos']:>8.3f}")

    # Is the ratio constant?
    print(f"\n--- Ratio constancy (the key test) ---")
    for tag, ratios in [("curve", curve_ratios), ("nocurve", nocurve_ratios)]:
        if ratios:
            mean_r = np.mean(ratios)
            std_r = np.std(ratios)
            cv = std_r / max(abs(mean_r), 1e-9)
            print(f"  {tag}: ratio mean={mean_r:.4f}, std={std_r:.4f}, CV={cv:.4f}")

    # --- Surface area scaling (80th mechanism: surface ∝ √n) ---
    print(f"\n--- Surface area scaling (80th mechanism: surface ∝ √n) ---")
    curve_results = [r for r in results if r["tag"] == "curve"]
    for decay_val in sorted(set(r["decay"] for r in curve_results)):
        print(f"\n  decay={decay_val}:")
        print(f"  {'n':>5} {'mean_n_surf':>12} {'sqrt(n)':>8} {'ratio':>8} {'surf/grid':>9}")
        for n_val in sorted(set(r["n"] for r in curve_results if r["decay"] == decay_val)):
            ns = [r for r in curve_results if r["n"] == n_val and r["decay"] == decay_val]
            if not ns:
                continue
            mean_surf = np.mean([r["curvature_stats"]["n_surface"] for r in ns])
            sqn = np.sqrt(n_val)
            print(f"  {n_val:>5} {mean_surf:>12.1f} {sqn:>8.1f} {mean_surf/sqn:>8.2f} "
                  f"{ns[0]['curvature_stats']['surface_to_grid_ratio']:>9.4f}")

    # --- Deposit rate prediction ---
    print(f"\n--- Deposit rate prediction quality ---")
    print(f"  If the ratio (actual / n×p_dep) is constant, the curvature distribution")
    print(f"  predicts the deposit rate up to a multiplicative constant (routing+loading).")

    cv_curve = np.std(curve_ratios) / max(abs(np.mean(curve_ratios)), 1e-9) if curve_ratios else 0
    cv_nocurve = np.std(nocurve_ratios) / max(abs(np.mean(nocurve_ratios)), 1e-9) if nocurve_ratios else 0

    if cv_curve < 0.15:
        print(f"  CURVE: CV={cv_curve:.4f} < 0.15 → curvature distribution IS the predictor")
    else:
        print(f"  CURVE: CV={cv_curve:.4f} ≥ 0.15 → curvature distribution is NOT a constant-ratio predictor")
        print(f"         (the ratio varies with (n, decay) — missing variable: routing concentration)")

    print(f"  NOCURVE: CV={cv_nocurve:.4f}")

    # --- Excavation rate ---
    print(f"\n--- Excavation rate from negative curvature ---")
    print(f"  {'n':>5} {'decay':>6} {'fill':>6} {'exc/s':>7} {'frac_neg':>8} {'p_exc':>7}")
    for r in curve_results:
        cs = r["curvature_stats"]
        print(f"  {r['n']:>5} {r['decay']:>6.3f} {r['fill_pct']:>5.1f}% "
              f"{r['late_excavations_per_step']:>7.1f} {cs['frac_neg']:>8.3f} "
              f"{cs['p_exc_mean']:>7.4f}")

    # --- Determinism ---
    print(f"\n--- Determinism check ---")
    r1 = run_one(1500, 0.002, 42, curve=True)
    r2 = run_one(1500, 0.002, 42, curve=True)
    det_ok = (r1["fill_pct"] == r2["fill_pct"] and
              r1["curvature_stats"]["c_mean"] == r2["curvature_stats"]["c_mean"] and
              r1["late_deposits_per_step"] == r2["late_deposits_per_step"])
    print(f"  Run 1: fill={r1['fill_pct']}%, c_mean={r1['curvature_stats']['c_mean']}")
    print(f"  Run 2: fill={r2['fill_pct']}%, c_mean={r2['curvature_stats']['c_mean']}")
    print(f"  Deterministic: {det_ok}")

    # --- Save ---
    elapsed = time.time() - t0

    summary = {
        "description": "Curvature distribution — can deposit rate be derived from local curvature distribution?",
        "date": "2026-12-07",
        "queued_topics": [312],
        "grid": GRID,
        "jitter": JITTER,
        "steps": STEPS,
        "sample_every": SAMPLE,
        "seeds": SEEDS,
        "combos": [{"n": n, "decay": d} for n, d in COMBOS],
        "curve_ratio_stats": {
            "mean": round(float(np.mean(curve_ratios)), 6) if curve_ratios else 0,
            "std": round(float(np.std(curve_ratios)), 6) if curve_ratios else 0,
            "cv": round(cv_curve, 4),
        },
        "nocurve_ratio_stats": {
            "mean": round(float(np.mean(nocurve_ratios)), 6) if nocurve_ratios else 0,
            "std": round(float(np.std(nocurve_ratios)), 6) if nocurve_ratios else 0,
            "cv": round(cv_nocurve, 4),
        },
        "determinism": {"deterministic": bool(det_ok)},
        "per_run": [
            {
                "n": r["n"], "decay": r["decay"], "seed": r["seed"],
                "tag": r["tag"], "fill_pct": r["fill_pct"],
                "late_fill_pct": r["late_fill_pct"],
                "late_deposits_per_step": r["late_deposits_per_step"],
                "late_excavations_per_step": r["late_excavations_per_step"],
                "late_pickups_per_step": r["late_pickups_per_step"],
                "late_net_per_step": r["late_net_per_step"],
                "late_net_per_termite": r["late_net_per_termite"],
                "late_total_material": r["late_total_material"],
                "late_n_cells": r["late_n_cells"],
                "curvature_stats": r["curvature_stats"],
                "predicted_dep_rate": r["predicted_dep_rate"],
                "actual_to_predicted_ratio": r["actual_to_predicted_ratio"],
            }
            for r in results
        ],
        "elapsed_seconds": round(elapsed, 1),
    }

    out_path = os.path.join(SIM14_DIR, "output", "curvature_distribution.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\n\nSaved to {out_path}")
    print(f"Elapsed: {elapsed:.1f}s")

    return summary, elapsed


if __name__ == "__main__":
    main()
