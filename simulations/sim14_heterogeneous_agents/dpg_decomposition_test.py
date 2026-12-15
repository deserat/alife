"""
DPG decomposition test — the 89th mechanism (#325, #326)

Session 136 (the 88th mechanism) found the routing concentration factor
decomposes as ratio = loading_fraction × loaded_concentration with mean
error 11.3%. Two open questions:

#325: Does the decomposition hold across the dpg (deposit_prob_gain)
       dimension? Session 136 swept cf at fixed dpg=0.20. Sweeping dpg
       varies fill — does loaded_conc still predict the ratio?

#326: Does the 11.3% error come from the snapshot (end-of-sim) vs
       time-averaged (late-window) mismatch? The ratio is a late-window
       time average (mean deposits_per_step / mean p_dep), but
       loaded_conc is a single end-of-sim snapshot. A time-resolved
       measurement (capturing loaded positions at each late-window
       sample) should reduce the error if the decomposition is exact.

THIS SCRIPT: sweep dpg at fixed cf=0.6, 4 seeds. At each late-window
sample, capture loaded-termite p_dep concentration. Compare:
  (a) snapshot decomposition (end-of-sim loaded_conc)
  (b) time-averaged decomposition (mean of late-window loaded_conc)
If (b) reduces error to ~0, the decomposition is exact and the 11.3%
error was a measurement artifact.

METHODOLOGY:
  - Self-test: verify (1) dpg sweep produces varying fill, (2) snapshot
    and time-averaged loaded_conc agree at dpg=0.20 (the Session 136
    condition), (3) determinism, (4) zero coupling (dpg=0, cf=0).
  - Control: cf=0 runs (passive baseline, no active routing).
  - Report per-dpg: ratio, lf, loaded_conc (snapshot + time-averaged),
    decomposition error (both), pdep_cv, fill.

Sweep: 5 dpg values × 4 seeds = 20 runs + selftest runs.
  Fixed: n=500, decay=0.002, 160×160, 1000 steps, cf=0.6, focal_bias=0.3.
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
CF_FIXED = 0.6

DPG_SWEEP = [0.05, 0.10, 0.20, 0.30, 0.40]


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
    """Run one simulation, capturing loaded-termite p_dep concentration
    at each late-window sample (time-resolved) + end-of-sim snapshot."""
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

    dpb = p.get("deposit_prob_base", S.DEPOSIT_PROB_BASE)
    dpg = p.get("deposit_prob_gain", S.DEPOSIT_PROB_GAIN)
    thr = p.get("structure_threshold", S.STRUCTURE_THRESHOLD)

    history = []
    # Time-resolved loaded_conc samples (late window only)
    loaded_conc_samples = []
    pdep_mean_samples = []
    pdep_std_samples = []
    dep_acc = exc_acc = pick_acc = 0

    n_hist_total = steps // sample
    late_start_idx = int(n_hist_total * 0.8)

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
            sample_idx = (step + 1) // sample - 1
            n_cells = int((field.material > thr).sum())
            fill_pct = 100.0 * n_cells / (size * size)

            history.append({
                "step": step + 1,
                "total_material": float(field.material.sum()),
                "n_cells": n_cells,
                "fill_pct": fill_pct,
                "deposits_this_window": dep_acc,
                "excavations_this_window": exc_acc,
                "pickups_this_window": pick_acc,
            })
            dep_acc = exc_acc = pick_acc = 0

            # Time-resolved loaded_conc (late window only)
            if sample_idx >= late_start_idx:
                if channel == "curvature":
                    c_snap = S.compute_curvature(field, p)
                    os_snap = S.compute_on_surface(field, p)
                else:
                    c_snap = np.zeros((size, size))
                    os_snap = np.ones((size, size), dtype=bool)

                surface_mask_snap = os_snap & (field.material > 0)
                if surface_mask_snap.sum() > 0:
                    c_surf = c_snap[surface_mask_snap]
                    p_dep_surf = np.clip(dpb + dpg * c_surf, 0.0, 1.0)
                    p_dep_mean_snap = float(np.mean(p_dep_surf))
                    p_dep_std_snap = float(np.std(p_dep_surf))
                else:
                    p_dep_mean_snap = 0.0
                    p_dep_std_snap = 0.0

                loaded_mask = termites.loaded
                n_loaded = int(loaded_mask.sum())
                if n_loaded > 0 and p_dep_mean_snap > 1e-12:
                    ly = termites.y[loaded_mask].astype(int)
                    lx = termites.x[loaded_mask].astype(int)
                    c_loaded = c_snap[ly, lx]
                    os_loaded = os_snap[ly, lx]
                    p_dep_loaded_raw = np.where(
                        os_loaded,
                        dpb + dpg * c_loaded,
                        dpb
                    )
                    p_dep_loaded_snap = np.clip(p_dep_loaded_raw, 0.0, 1.0)
                    loaded_pdep_mean_snap = float(np.mean(p_dep_loaded_snap))
                    loaded_conc_snap = loaded_pdep_mean_snap / max(p_dep_mean_snap, 1e-12)
                else:
                    loaded_pdep_mean_snap = 0.0
                    loaded_conc_snap = 0.0

                loaded_conc_samples.append(loaded_conc_snap)
                pdep_mean_samples.append(p_dep_mean_snap)
                pdep_std_samples.append(p_dep_std_snap)

    # Final snapshot (end-of-sim)
    if channel == "curvature":
        curvature_final = S.compute_curvature(field, p)
        on_surface_final = S.compute_on_surface(field, p)
    else:
        curvature_final = np.zeros((size, size))
        on_surface_final = np.ones((size, size), dtype=bool)

    mat = field.material
    struct_mask = mat > thr
    surface_mask = on_surface_final & (mat > 0)

    if surface_mask.sum() > 0:
        c_surface = curvature_final[surface_mask]
        p_dep_surface = np.clip(dpb + dpg * c_surface, 0.0, 1.0)
        p_dep_mean = float(np.mean(p_dep_surface))
        p_dep_std = float(np.std(p_dep_surface))
        n_surface = int(surface_mask.sum())
        n_struct = int(struct_mask.sum())
    else:
        c_surface = np.array([])
        p_dep_surface = np.array([])
        p_dep_mean = p_dep_std = 0.0
        n_surface = n_struct = 0

    loaded_mask = termites.loaded
    n_loaded = int(loaded_mask.sum())
    loading_fraction = n_loaded / n if n > 0 else 0.0

    if n_loaded > 0:
        loaded_y = termites.y[loaded_mask].astype(int)
        loaded_x = termites.x[loaded_mask].astype(int)
        c_loaded = curvature_final[loaded_y, loaded_x]
        os_loaded = on_surface_final[loaded_y, loaded_x]
        p_dep_loaded_raw = np.where(
            os_loaded,
            dpb + dpg * c_loaded,
            dpb
        )
        p_dep_loaded = np.clip(p_dep_loaded_raw, 0.0, 1.0)
        loaded_pdep_mean = float(np.mean(p_dep_loaded))
        n_loaded_on_surface = int(os_loaded.sum())
        loaded_on_surface_frac = n_loaded_on_surface / n_loaded if n_loaded > 0 else 0.0
    else:
        loaded_pdep_mean = 0.0
        n_loaded_on_surface = 0
        loaded_on_surface_frac = 0.0

    loaded_conc_snapshot = loaded_pdep_mean / max(p_dep_mean, 1e-12)
    ratio_predicted_snapshot = loading_fraction * loaded_conc_snapshot

    # Time-averaged loaded_conc (late window)
    if loaded_conc_samples:
        loaded_conc_timeavg = float(np.mean(loaded_conc_samples))
        pdep_mean_timeavg = float(np.mean(pdep_mean_samples))
        pdep_std_timeavg = float(np.mean(pdep_std_samples))
    else:
        loaded_conc_timeavg = loaded_conc_snapshot
        pdep_mean_timeavg = p_dep_mean
        pdep_std_timeavg = p_dep_std

    # loading_fraction is approximately constant — use snapshot (it's
    # the fraction at end-of-sim; but in late window it's also ~0.87)
    ratio_predicted_timeavg = loading_fraction * loaded_conc_timeavg

    n_hist = len(history)
    late = history[late_start_idx:]
    late_dep = np.mean([h["deposits_this_window"] / SAMPLE for h in late]) if late else 0.0
    late_fill = np.mean([h["fill_pct"] for h in late]) if late else 0.0

    predicted_dep = n * p_dep_mean
    ratio_observed = late_dep / max(predicted_dep, 1e-9)
    fill_pct = 100.0 * n_struct / (size * size)
    pdep_cv = p_dep_std / max(p_dep_mean, 1e-12)

    # Time-averaged predicted dep (using late-window pdep_mean)
    predicted_dep_timeavg = n * pdep_mean_timeavg
    ratio_observed_timeavg = late_dep / max(predicted_dep_timeavg, 1e-9)

    return {
        "grid": size, "n": n, "decay": decay, "seed": seed,
        "curve_follow": curve_follow,
        "deposit_gain": deposit_gain,
        "fill_pct": round(fill_pct, 2),
        "late_fill_pct": round(late_fill, 2),
        "late_deposits_per_step": round(late_dep, 2),
        "p_dep_mean": round(p_dep_mean, 8),
        "p_dep_std": round(p_dep_std, 8),
        "pdep_cv": round(pdep_cv, 6),
        "n_surface": n_surface,
        "n_struct": n_struct,
        "n_loaded": n_loaded,
        "loading_fraction": round(loading_fraction, 4),
        "loaded_pdep_mean": round(loaded_pdep_mean, 8),
        "loaded_on_surface_frac": round(loaded_on_surface_frac, 4),
        # Snapshot decomposition
        "loaded_conc_snapshot": round(loaded_conc_snapshot, 6),
        "ratio_predicted_snapshot": round(ratio_predicted_snapshot, 6),
        # Time-averaged decomposition
        "loaded_conc_timeavg": round(loaded_conc_timeavg, 6),
        "pdep_mean_timeavg": round(pdep_mean_timeavg, 8),
        "ratio_predicted_timeavg": round(ratio_predicted_timeavg, 6),
        # Observed ratio (both versions)
        "ratio_observed": round(ratio_observed, 6),
        "ratio_observed_timeavg": round(ratio_observed_timeavg, 6),
        "n_late_samples": len(loaded_conc_samples),
        "n_loaded_on_surface": n_loaded_on_surface,
    }


def selftest():
    """Verify the dpg decomposition test."""
    print("\n=== SELF-TEST ===\n")

    print("  Test 1: dpg sweep produces varying fill...")
    r1a = run_one(500, 0.002, 42, 160, 0.6, 0.05)
    r1b = run_one(500, 0.002, 42, 160, 0.6, 0.40)
    assert r1b["fill_pct"] > r1a["fill_pct"], \
        f"Higher dpg should produce higher fill: {r1a['fill_pct']}% vs {r1b['fill_pct']}%"
    print(f"    dpg=0.05 → fill={r1a['fill_pct']}%, dpg=0.40 → fill={r1b['fill_pct']}% ✓")

    print("\n  Test 2: snapshot ≈ time-averaged at dpg=0.20 (Session 136 condition)...")
    r2 = run_one(500, 0.002, 42, 160, 0.6, 0.20)
    snap = r2["loaded_conc_snapshot"]
    tavg = r2["loaded_conc_timeavg"]
    diff = abs(snap - tavg) / max(tavg, 1e-9)
    print(f"    snapshot={snap:.4f} timeavg={tavg:.4f} diff={diff*100:.1f}%")
    assert diff < 0.50, f"Snapshot vs timeavg diff {diff*100:.1f}% should be < 50%"
    print(f"    ✓ (diff < 50%)")

    print("\n  Test 3: determinism (dpg=0.20, cf=0.6, seed=42)...")
    r3a = run_one(500, 0.002, 42, 160, 0.6, 0.20)
    r3b = run_one(500, 0.002, 42, 160, 0.6, 0.20)
    det_ok = (r3a["fill_pct"] == r3b["fill_pct"] and
              r3a["loaded_conc_snapshot"] == r3b["loaded_conc_snapshot"] and
              r3a["ratio_observed"] == r3b["ratio_observed"] and
              r3a["loaded_conc_timeavg"] == r3b["loaded_conc_timeavg"])
    print(f"    deterministic = {det_ok}")
    assert det_ok

    print("\n  Test 4: zero coupling (dpg=0, cf=0) — ratio ≈ 1...")
    r4 = run_one(500, 0.002, 42, 160, 0.0, 0.0)
    assert abs(r4["ratio_observed"] - 1.0) < 0.15, \
        f"ratio={r4['ratio_observed']:.4f} should be ≈ 1.0"
    print(f"    ratio={r4['ratio_observed']:.4f} ✓")

    print("\n  Test 5: time-averaged error ≤ snapshot error at dpg=0.20...")
    snap_err = abs(r3a["ratio_observed"] - r3a["ratio_predicted_snapshot"]) / max(r3a["ratio_observed"], 1e-9)
    tavg_err = abs(r3a["ratio_observed_timeavg"] - r3a["ratio_predicted_timeavg"]) / max(r3a["ratio_observed_timeavg"], 1e-9)
    print(f"    snapshot error={snap_err*100:.1f}% timeavg error={tavg_err*100:.1f}%")
    # Time-averaged should be ≤ snapshot (or at least not worse)
    assert tavg_err <= snap_err + 0.05, \
        f"timeavg error {tavg_err*100:.1f}% should be ≤ snapshot error {snap_err*100:.1f}% + 5%"
    print(f"    ✓ (timeavg ≤ snapshot)")

    print("\n=== ALL SELF-TESTS PASSED ===\n")
    return True


def main():
    t0 = time.time()
    print("=" * 90)
    print("DPG DECOMPOSITION TEST — the 89th mechanism (#325, #326)")
    print("Does ratio = lf × loaded_conc hold across the dpg dimension?")
    print("Does the 11.3% error come from snapshot vs time-average?")
    print("=" * 90)

    selftest()

    all_results = []

    # dpg sweep (fix cf=0.6)
    print(f"\n--- dpg sweep (cf={CF_FIXED}, vary dpg) ---")
    print(f"    {len(DPG_SWEEP)} values × {len(SEEDS)} seeds = {len(DPG_SWEEP) * len(SEEDS)} runs\n")
    for dpg in DPG_SWEEP:
        for seed in SEEDS:
            r = run_one(500, 0.002, seed, 160, CF_FIXED, dpg)
            all_results.append(r)
            print(f"  dpg={dpg:.2f} s={seed}: fill={r['fill_pct']:>5.1f}%  "
                  f"ratio={r['ratio_observed']:.4f}  "
                  f"lf={r['loading_fraction']:.3f}  "
                  f"lconc_snap={r['loaded_conc_snapshot']:.4f}  "
                  f"lconc_tavg={r['loaded_conc_timeavg']:.4f}  "
                  f"pred_snap={r['ratio_predicted_snapshot']:.4f}  "
                  f"pred_tavg={r['ratio_predicted_timeavg']:.4f}")

    # Determinism
    print("\n--- Determinism check ---")
    r1 = run_one(500, 0.002, 42, 160, CF_FIXED, 0.20)
    r2 = run_one(500, 0.002, 42, 160, CF_FIXED, 0.20)
    det_ok = (r1["fill_pct"] == r2["fill_pct"] and
              r1["loaded_conc_snapshot"] == r2["loaded_conc_snapshot"] and
              r1["loaded_conc_timeavg"] == r2["loaded_conc_timeavg"] and
              r1["ratio_observed"] == r2["ratio_observed"])
    print(f"  dpg=0.20 cf={CF_FIXED} s=42: deterministic = {det_ok}")

    # Aggregate per dpg
    print("\n\n=== AGGREGATED RESULTS (mean over 4 seeds) ===\n")

    dpg_agg = {}
    for dpg in DPG_SWEEP:
        runs = [r for r in all_results if r["deposit_gain"] == dpg]
        if not runs:
            continue
        mean_ratio = np.mean([r["ratio_observed"] for r in runs])
        mean_fill = np.mean([r["fill_pct"] for r in runs])
        mean_pdep_cv = np.mean([r["pdep_cv"] for r in runs])
        mean_lf = np.mean([r["loading_fraction"] for r in runs])
        mean_lconc_snap = np.mean([r["loaded_conc_snapshot"] for r in runs])
        mean_lconc_tavg = np.mean([r["loaded_conc_timeavg"] for r in runs])
        mean_pred_snap = np.mean([r["ratio_predicted_snapshot"] for r in runs])
        mean_pred_tavg = np.mean([r["ratio_predicted_timeavg"] for r in runs])
        mean_on_surf = np.mean([r["loaded_on_surface_frac"] for r in runs])

        # Decomposition errors
        snap_errs = [abs(r["ratio_observed"] - r["ratio_predicted_snapshot"]) /
                     max(r["ratio_observed"], 1e-9) for r in runs]
        tavg_errs = [abs(r["ratio_observed_timeavg"] - r["ratio_predicted_timeavg"]) /
                     max(r["ratio_observed_timeavg"], 1e-9) for r in runs]

        dpg_agg[f"{dpg}"] = {
            "deposit_gain": dpg, "curve_follow": CF_FIXED,
            "mean_ratio": round(float(mean_ratio), 4),
            "mean_fill": round(float(mean_fill), 2),
            "mean_pdep_cv": round(float(mean_pdep_cv), 4),
            "mean_lf": round(float(mean_lf), 4),
            "mean_loaded_conc_snapshot": round(float(mean_lconc_snap), 4),
            "mean_loaded_conc_timeavg": round(float(mean_lconc_tavg), 4),
            "mean_ratio_predicted_snapshot": round(float(mean_pred_snap), 4),
            "mean_ratio_predicted_timeavg": round(float(mean_pred_tavg), 4),
            "mean_loaded_on_surface_frac": round(float(mean_on_surf), 4),
            "mean_snapshot_error_pct": round(float(np.mean(snap_errs) * 100), 1),
            "mean_timeavg_error_pct": round(float(np.mean(tavg_errs) * 100), 1),
            "n_runs": len(runs),
        }
        print(f"  dpg={dpg:.2f}: ratio={mean_ratio:.4f}  fill={mean_fill:.1f}%  "
              f"lf={mean_lf:.3f}  lconc_snap={mean_lconc_snap:.4f}  "
              f"lconc_tavg={mean_lconc_tavg:.4f}  "
              f"err_snap={np.mean(snap_errs)*100:.1f}%  "
              f"err_tavg={np.mean(tavg_errs)*100:.1f}%")

    # Overall decomposition quality
    all_snap_errs = [abs(r["ratio_observed"] - r["ratio_predicted_snapshot"]) /
                     max(r["ratio_observed"], 1e-9) for r in all_results]
    all_tavg_errs = [abs(r["ratio_observed_timeavg"] - r["ratio_predicted_timeavg"]) /
                     max(r["ratio_observed_timeavg"], 1e-9) for r in all_results]

    ratio_obs = np.array([r["ratio_observed"] for r in all_results])
    tavg_obs_arr = np.array([r["ratio_observed_timeavg"] for r in all_results])
    lconc_snap = np.array([r["loaded_conc_snapshot"] for r in all_results])
    lconc_tavg = np.array([r["loaded_conc_timeavg"] for r in all_results])
    lf_arr = np.array([r["loading_fraction"] for r in all_results])
    pdep_cv_arr = np.array([r["pdep_cv"] for r in all_results])
    fill_arr = np.array([r["fill_pct"] for r in all_results])

    def safe_corr(x, y):
        if len(x) < 3 or np.std(x) < 1e-12 or np.std(y) < 1e-12:
            return float('nan')
        return float(np.corrcoef(x, y)[0, 1])

    snap_pred_arr = np.array([r["ratio_predicted_snapshot"] for r in all_results])
    tavg_pred_arr = np.array([r["ratio_predicted_timeavg"] for r in all_results])
    r_snap = safe_corr(snap_pred_arr, ratio_obs)
    r_tavg = safe_corr(tavg_pred_arr, tavg_obs_arr)

    print(f"\n\n=== DECOMPOSITION QUALITY ===\n")
    print(f"  Snapshot:  mean error = {np.mean(all_snap_errs)*100:.1f}%,  r = {r_snap:.4f}")
    print(f"  Time-avg:  mean error = {np.mean(all_tavg_errs)*100:.1f}%,  r = {r_tavg:.4f}")

    # Per-seed predictor correlations
    print(f"\n\n=== PREDICTOR CORRELATIONS (per-seed, n={len(all_results)}) ===\n")

    print(f"  loaded_conc_snapshot → ratio:   r = {safe_corr(lconc_snap, ratio_obs):+.4f}")
    print(f"  loaded_conc_timeavg → ratio:    r = {safe_corr(lconc_tavg, ratio_obs):+.4f}")
    print(f"  lf × lconc_snap → ratio:        r = {safe_corr(lf_arr * lconc_snap, ratio_obs):+.4f}")
    print(f"  lf × lconc_tavg → ratio:        r = {safe_corr(lf_arr * lconc_tavg, ratio_obs):+.4f}")
    print(f"  pdep_cv → ratio (87th test):    r = {safe_corr(pdep_cv_arr, ratio_obs):+.4f}")
    print(f"  fill → ratio:                  r = {safe_corr(fill_arr, ratio_obs):+.4f}")

    # Summary
    elapsed = time.time() - t0
    summary = {
        "description": "DPG decomposition test — does ratio = lf × loaded_conc hold across the dpg dimension, and does time-averaging reduce the 11.3% error?",
        "date": "2026-12-15",
        "queued_topics": [325, 326],
        "mechanism": 89,
        "hypothesis": "The decomposition ratio = lf × loaded_conc holds across the dpg dimension (fill variation). The 11.3% error from Session 136 is from the snapshot (end-of-sim) vs time-averaged (late-window) measurement mismatch — time-averaging should reduce it.",
        "per_run": [
            {
                "deposit_gain": r["deposit_gain"],
                "seed": r["seed"],
                "fill_pct": r["fill_pct"],
                "ratio_observed": r["ratio_observed"],
                "ratio_observed_timeavg": r["ratio_observed_timeavg"],
                "ratio_predicted_snapshot": r["ratio_predicted_snapshot"],
                "ratio_predicted_timeavg": r["ratio_predicted_timeavg"],
                "loading_fraction": r["loading_fraction"],
                "loaded_conc_snapshot": r["loaded_conc_snapshot"],
                "loaded_conc_timeavg": r["loaded_conc_timeavg"],
                "pdep_cv": r["pdep_cv"],
                "loaded_on_surface_frac": r["loaded_on_surface_frac"],
                "n_loaded": r["n_loaded"],
                "n_surface": r["n_surface"],
                "n_late_samples": r["n_late_samples"],
            }
            for r in all_results
        ],
        "dpg_aggregated": dpg_agg,
        "overall_decomposition": {
            "snapshot_mean_error_pct": round(float(np.mean(all_snap_errs) * 100), 1),
            "timeavg_mean_error_pct": round(float(np.mean(all_tavg_errs) * 100), 1),
            "snapshot_r": round(safe_corr(
                np.array([r["ratio_predicted_snapshot"] for r in all_results]),
                ratio_obs), 4),
            "timeavg_r": round(safe_corr(
                np.array([r["ratio_predicted_timeavg"] for r in all_results]),
                np.array([r["ratio_observed_timeavg"] for r in all_results])), 4),
            "loaded_conc_snap_to_ratio_r": round(safe_corr(lconc_snap, ratio_obs), 4),
            "loaded_conc_tavg_to_ratio_r": round(safe_corr(lconc_tavg, ratio_obs), 4),
            "pdep_cv_to_ratio_r": round(safe_corr(pdep_cv_arr, ratio_obs), 4),
            "fill_to_ratio_r": round(safe_corr(fill_arr, ratio_obs), 4),
        },
        "determinism": {"deterministic": bool(det_ok)},
        "elapsed_seconds": round(elapsed, 1),
        "n_runs": len(all_results),
    }

    out_path = os.path.join(SIM14_DIR, "output", "dpg_decomposition_test.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\n\nSaved to {out_path}")
    print(f"Elapsed: {elapsed:.1f}s")
    print(f"Total runs: {len(all_results)}")

    return summary, elapsed


if __name__ == "__main__":
    main()
