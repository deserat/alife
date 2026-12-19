#!/usr/bin/env python3
"""Loaded-on-surface surface mask test — queued-topic #327.

The 87th mechanism (Simpson's paradox, Session 135) found loaded_on_surface
drops from 0.990 (cf=0) to 0.631 (cf=1.0). Is this a separate routing effect
(off-surface concentration — loaded termites sent to empty concavity tips) or
a measurement artifact (the binary surface mask misses edge cells)?

Test: compute loaded_on_surface with THREE surface mask definitions:
  (a) on_surface (current: material > 0 | 1-ring dilated struct)
  (b) material > 0 (soft: any material at the loaded termite's position)
  (c) 2-ring dilation (material > 0 | 2-ring dilated struct)

If (c) stabilizes, the drop is a dilation-width artifact. If all three drop,
the drop is a real routing effect — loaded termites go to empty concavities
far from the struct body.

Sweep: 6 cf values × 4 seeds = 24 runs + selftest.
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
CF_SWEEP = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
DPG_FIXED = 0.20


def dilate_struct(mat, thr, rings=1):
    """Dilate struct mask by N Moore rings."""
    struct = mat > thr
    dil = struct.copy()
    for _ in range(rings):
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                dil |= np.roll(np.roll(dil, dy, 0), dx, 1)
    return dil


def make_params(n, decay, grid_size, curve_follow, deposit_gain):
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
    """Run one simulation, capturing loaded_on_surface with 3 mask definitions."""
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

    # Final state
    mat = field.material
    thr = p.get("structure_threshold", S.STRUCTURE_THRESHOLD)

    # Three surface mask definitions
    on_surface_1ring = S.compute_on_surface(field, p)  # material > 0 | 1-ring dil
    on_surface_2ring = (mat > 0) | dilate_struct(mat, thr, rings=2)
    mat_nonzero = mat > 0

    # Loaded termite positions
    loaded_mask = termites.loaded
    n_loaded = int(loaded_mask.sum())
    n = p["n_termites"]

    if n_loaded > 0:
        loaded_y = termites.y[loaded_mask].astype(int)
        loaded_x = termites.x[loaded_mask].astype(int)

        # Material values at loaded positions
        mat_at_loaded = mat[loaded_y, loaded_x]
        mean_mat_loaded = float(np.mean(mat_at_loaded))
        frac_mat_zero = float(np.mean(mat_at_loaded == 0))

        # On-surface fractions with 3 definitions
        on_surf_1ring = on_surface_1ring[loaded_y, loaded_x]
        on_surf_2ring = on_surface_2ring[loaded_y, loaded_x]
        mat_nz = mat_nonzero[loaded_y, loaded_x]

        loaded_on_surf_1ring = float(np.mean(on_surf_1ring))
        loaded_on_surf_2ring = float(np.mean(on_surf_2ring))
        loaded_on_mat_nz = float(np.mean(mat_nz))

        # Also: distance from struct for loaded termites not on surface
        struct_mask = mat > thr
        if struct_mask.sum() > 0:
            # Manual BFS distance from struct (cap at 5 for efficiency)
            dist_map = np.full((size, size), 99, dtype=int)
            dist_map[struct_mask] = 0
            for d in range(1, 6):
                prev = dist_map <= d - 1
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        if dy == 0 and dx == 0:
                            continue
                        prev |= np.roll(np.roll(prev, dy, 0), dx, 1)
                new_cells = prev & (dist_map == 99)
                dist_map[new_cells] = d
            dist_at_loaded = dist_map[loaded_y, loaded_x].astype(float)
            mean_dist_loaded = float(np.mean(dist_at_loaded))
            offsurf_mask = ~on_surf_1ring
            mean_dist_offsurf = float(np.mean(dist_at_loaded[offsurf_mask])) if offsurf_mask.sum() > 0 else -1.0
        else:
            mean_dist_loaded = -1.0
            mean_dist_offsurf = -1.0
    else:
        mean_mat_loaded = 0.0
        frac_mat_zero = 0.0
        loaded_on_surf_1ring = 0.0
        loaded_on_surf_2ring = 0.0
        loaded_on_mat_nz = 0.0
        mean_dist_loaded = -1.0
        mean_dist_offsurf = -1.0

    fill_pct = 100.0 * int((mat > thr).sum()) / (size * size)

    return {
        "grid": size, "n": n, "decay": decay, "seed": seed,
        "curve_follow": curve_follow,
        "deposit_gain": deposit_gain,
        "fill_pct": round(fill_pct, 2),
        "n_loaded": n_loaded,
        "loading_fraction": round(n_loaded / n, 4) if n > 0 else 0.0,
        "loaded_on_surf_1ring": round(loaded_on_surf_1ring, 4),
        "loaded_on_surf_2ring": round(loaded_on_surf_2ring, 4),
        "loaded_on_mat_nz": round(loaded_on_mat_nz, 4),
        "mean_mat_loaded": round(mean_mat_loaded, 6),
        "frac_mat_zero_loaded": round(frac_mat_zero, 4),
        "mean_dist_loaded": round(mean_dist_loaded, 4),
        "mean_dist_offsurf": round(mean_dist_offsurf, 4),
    }


def selftest():
    print("\n=== SELF-TEST ===\n")

    print("  Test 1: cf=0 — loaded_on_surf ≈ 1 (no routing, termites on material)...")
    r1 = run_one(500, 0.002, 42, 160, 0.0, 0.20)
    print(f"    1ring={r1['loaded_on_surf_1ring']:.4f}  "
          f"2ring={r1['loaded_on_surf_2ring']:.4f}  "
          f"mat_nz={r1['loaded_on_mat_nz']:.4f}  "
          f"fill={r1['fill_pct']:.1f}%")
    assert r1["loaded_on_surf_1ring"] > 0.90, \
        f"cf=0 loaded_on_surf should be >0.90, got {r1['loaded_on_surf_1ring']}"
    print("    ✓")

    print("\n  Test 2: cf=1.0 — loaded_on_surf < cf=0 (routing sends off-surface)...")
    r2 = run_one(500, 0.002, 42, 160, 1.0, 0.20)
    print(f"    1ring={r2['loaded_on_surf_1ring']:.4f}  "
          f"2ring={r2['loaded_on_surf_2ring']:.4f}  "
          f"mat_nz={r2['loaded_on_mat_nz']:.4f}  "
          f"fill={r2['fill_pct']:.1f}%")
    assert r2["loaded_on_surf_1ring"] < r1["loaded_on_surf_1ring"], \
        "cf=1 should have lower loaded_on_surf than cf=0"
    print("    ✓")

    print("\n  Test 3: 2ring >= 1ring >= mat_nz (nesting)...")
    assert r2["loaded_on_surf_2ring"] >= r2["loaded_on_surf_1ring"], \
        "2ring should be >= 1ring (broader mask)"
    assert r2["loaded_on_surf_1ring"] >= r2["loaded_on_mat_nz"], \
        "1ring should be >= mat_nz (1ring includes dilation)"
    print(f"    2ring={r2['loaded_on_surf_2ring']:.4f} >= "
          f"1ring={r2['loaded_on_surf_1ring']:.4f} >= "
          f"mat_nz={r2['loaded_on_mat_nz']:.4f} ✓")

    print("\n  Test 4: determinism (cf=0.6, dpg=0.20, seed=42)...")
    r3a = run_one(500, 0.002, 42, 160, 0.6, 0.20)
    r3b = run_one(500, 0.002, 42, 160, 0.6, 0.20)
    det_ok = (r3a["fill_pct"] == r3b["fill_pct"] and
              r3a["loaded_on_surf_1ring"] == r3b["loaded_on_surf_1ring"] and
              r3a["loaded_on_surf_2ring"] == r3b["loaded_on_surf_2ring"])
    print(f"    deterministic = {det_ok}")
    assert det_ok

    print("\n=== ALL SELF-TESTS PASSED ===\n")
    return True


def main():
    t0 = time.time()
    print("=" * 90)
    print("LOADED-ON-SURFACE MASK TEST — queued-topic #327")
    print("Is the loaded_on_surface drop a routing effect or a mask artifact?")
    print("=" * 90)

    selftest()

    all_results = []

    print(f"\n--- cf sweep (dpg=0.20, vary cf) ---")
    print(f"    {len(CF_SWEEP)} values × {len(SEEDS)} seeds = {len(CF_SWEEP) * len(SEEDS)} runs\n")

    for cf in CF_SWEEP:
        for seed in SEEDS:
            r = run_one(500, 0.002, seed, 160, cf, 0.20)
            all_results.append(r)
            print(f"  cf={cf:.1f} s={seed}: fill={r['fill_pct']:>5.1f}%  "
                  f"1ring={r['loaded_on_surf_1ring']:.4f}  "
                  f"2ring={r['loaded_on_surf_2ring']:.4f}  "
                  f"mat_nz={r['loaded_on_mat_nz']:.4f}  "
                  f"mat0frac={r['frac_mat_zero_loaded']:.3f}  "
                  f"dist_off={r['mean_dist_offsurf']:.2f}")

    # Determinism
    print("\n--- Determinism check ---")
    r1 = run_one(500, 0.002, 42, 160, 0.8, 0.20)
    r2 = run_one(500, 0.002, 42, 160, 0.8, 0.20)
    det_ok = (r1["fill_pct"] == r2["fill_pct"] and
              r1["loaded_on_surf_1ring"] == r2["loaded_on_surf_1ring"])
    print(f"  cf=0.8 dpg=0.20 s=42: deterministic = {det_ok}")
    assert det_ok

    # Aggregate per cf
    print("\n\n=== AGGREGATED RESULTS (mean over 4 seeds) ===\n")
    print(f"  {'cf':>4s}  {'fill':>6s}  {'1ring':>7s}  {'2ring':>7s}  "
          f"{'mat_nz':>7s}  {'mat0frac':>8s}  {'dist_off':>8s}")

    cf_agg = {}
    for cf in CF_SWEEP:
        runs = [r for r in all_results if r["curve_follow"] == cf]
        if not runs:
            continue
        m1 = np.mean([r["loaded_on_surf_1ring"] for r in runs])
        m2 = np.mean([r["loaded_on_surf_2ring"] for r in runs])
        m3 = np.mean([r["loaded_on_mat_nz"] for r in runs])
        m_fill = np.mean([r["fill_pct"] for r in runs])
        m_mat0 = np.mean([r["frac_mat_zero_loaded"] for r in runs])
        m_dist = np.mean([r["mean_dist_offsurf"] for r in runs
                          if r["mean_dist_offsurf"] >= 0])

        cf_agg[f"{cf}"] = {
            "curve_follow": cf, "deposit_gain": 0.20,
            "mean_fill": round(float(m_fill), 2),
            "mean_loaded_on_surf_1ring": round(float(m1), 4),
            "mean_loaded_on_surf_2ring": round(float(m2), 4),
            "mean_loaded_on_mat_nz": round(float(m3), 4),
            "mean_frac_mat_zero": round(float(m_mat0), 4),
            "mean_dist_offsurf": round(float(m_dist), 4),
            "n_runs": len(runs),
        }
        print(f"  {cf:>4.1f}  {m_fill:>5.1f}%  {m1:>7.4f}  {m2:>7.4f}  "
              f"{m3:>7.4f}  {m_mat0:>8.4f}  {m_dist:>8.3f}")

    # Analysis: does 2ring stabilize?
    print("\n\n=== ANALYSIS: does the 2-ring dilation stabilize? ===\n")
    cf_vals = [float(cf) for cf in CF_SWEEP]
    m1_vals = [cf_agg[f"{cf}"]["mean_loaded_on_surf_1ring"] for cf in cf_vals]
    m2_vals = [cf_agg[f"{cf}"]["mean_loaded_on_surf_2ring"] for cf in cf_vals]
    m3_vals = [cf_agg[f"{cf}"]["mean_loaded_on_mat_nz"] for cf in cf_vals]

    drop_1ring = m1_vals[0] - m1_vals[-1]
    drop_2ring = m2_vals[0] - m2_vals[-1]
    drop_matnz = m3_vals[0] - m3_vals[-1]

    print(f"  1ring drop (cf=0 → cf=1): {m1_vals[0]:.4f} → {m1_vals[-1]:.4f} = {drop_1ring:.4f}")
    print(f"  2ring drop (cf=0 → cf=1): {m2_vals[0]:.4f} → {m2_vals[-1]:.4f} = {drop_2ring:.4f}")
    print(f"  mat_nz drop (cf=0 → cf=1): {m3_vals[0]:.4f} → {m3_vals[-1]:.4f} = {drop_matnz:.4f}")

    if drop_2ring < drop_1ring * 0.3:
        verdict = "MASK ARTIFACT — 2-ring dilation stabilizes; the drop is from dilation width"
    elif drop_2ring < drop_1ring * 0.6:
        verdict = "PARTIAL — 2-ring reduces but does not eliminate the drop"
    else:
        verdict = "REAL ROUTING EFFECT — all three masks drop; loaded termites go to empty concavities"

    print(f"\n  Verdict: {verdict}")

    # Mean material at loaded positions
    print("\n\n=== MATERIAL AT LOADED POSITIONS ===\n")
    print(f"  {'cf':>4s}  {'mean_mat':>10s}  {'frac_mat0':>10s}")
    for cf in cf_vals:
        runs = [r for r in all_results if r["curve_follow"] == cf]
        mm = np.mean([r["mean_mat_loaded"] for r in runs])
        fm = np.mean([r["frac_mat_zero_loaded"] for r in runs])
        print(f"  {cf:>4.1f}  {mm:>10.6f}  {fm:>10.4f}")

    # Save results
    outpath = os.path.join(SIM14_DIR, "output", "loaded_on_surface_test.json")
    os.makedirs(os.path.dirname(outpath), exist_ok=True)
    with open(outpath, "w") as f:
        json.dump({
            "all_results": all_results,
            "cf_agg": cf_agg,
            "verdict": verdict,
            "drop_1ring": round(drop_1ring, 4),
            "drop_2ring": round(drop_2ring, 4),
            "drop_matnz": round(drop_matnz, 4),
        }, f, indent=2)
    print(f"\n  Results saved to {outpath}")

    elapsed = time.time() - t0
    print(f"\n  Elapsed: {elapsed:.1f}s")
    print("\n" + "=" * 90)
    print("DONE")
    print("=" * 90)


if __name__ == "__main__":
    main()
