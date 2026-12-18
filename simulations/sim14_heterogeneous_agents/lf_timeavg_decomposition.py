"""
Loading-fraction time-averaging — the 92nd mechanism (#330)

Session 137 (the 89th mechanism) found the decomposition ratio = lf ×
loaded_conc holds across the dpg dimension (r=+0.987), but time-averaging
loaded_conc made the error WORSE (7.4% → 10.7%) because loading_fraction (lf)
is a snapshot while loaded_conc is time-averaged — they're on different time
scales. The loading_fraction drops during the late window (more agents loaded
as the structure grows), so lf_snap × loaded_conc_tavg overestimates.

Queued-topic #330: time-average BOTH lf and loaded_conc. If the decomposition
is exact at each time-point, then lf(t) × loaded_conc(t) should be a better
predictor of the per-step ratio than either snapshot or time-averaged variants.

THIS SCRIPT: sweep dpg at fixed cf=0.6, 4 seeds. At each late-window sample,
capture BOTH loading_fraction and loaded_conc. Compare four decompositions:
  (a) lf_snap × lconc_snap       (both end-of-sim)
  (b) lf_snap × lconc_tavg       (snapshot lf, time-avg loaded_conc — Session 137)
  (c) lf_tavg × lconc_tavg       (both time-averaged — NEW)
  (d) mean[lf(t) × lconc(t)]    (per-sample product, then averaged — NEW)

If (c) or (d) reduces the error to ~0%, the decomposition is exact and the
89th mechanism's error inflation was a time-scale mismatch.

METHODOLOGY:
  - Self-test: verify (1) dpg sweep produces varying fill, (2) determinism,
    (3) zero coupling (dpg=0, cf=0), (4) lf_tavg ≠ lf_snap (lf varies
    through time).
  - Control: cf=0 runs (passive baseline, no active routing).
  - Report per-dpg: fill, ratio, lf (snap + tavg), loaded_conc (snap + tavg),
    all four decomposition errors, lf trajectory (first vs last late-window).

Sweep: 5 dpg values × 4 seeds = 20 runs + selftest + no-curve control.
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


def run_one(n, decay, seed, grid_size, curve_follow, deposit_gain,
            channel="curvature"):
    """Run one simulation, capturing loading_fraction AND loaded_conc at
    each late-window sample (time-resolved) + end-of-sim snapshot.

    Returns the four decomposition variants plus lf trajectory.
    """
    p = make_params(n, decay, grid_size, curve_follow, deposit_gain)
    p["channel"] = channel
    size = grid_size
    steps = p.get("steps", STEPS)
    sample = p.get("sample_every", SAMPLE)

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
    # Time-resolved samples (late window only)
    lf_samples = []          # loading_fraction at each late-window sample
    loaded_conc_samples = []  # loaded_conc at each late-window sample
    pdep_mean_samples = []
    pdep_std_samples = []
    per_sample_ratio = []     # lf(t) × lconc(t) at each sample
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

            # Time-resolved measurements (late window only)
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
                lf_snap_t = n_loaded / n if n > 0 else 0.0
                lf_samples.append(lf_snap_t)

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
                    loaded_conc_snap_t = loaded_pdep_mean_snap / max(
                        p_dep_mean_snap, 1e-12)
                else:
                    loaded_pdep_mean_snap = 0.0
                    loaded_conc_snap_t = 0.0

                loaded_conc_samples.append(loaded_conc_snap_t)
                pdep_mean_samples.append(p_dep_mean_snap)
                pdep_std_samples.append(p_dep_std_snap)
                per_sample_ratio.append(lf_snap_t * loaded_conc_snap_t)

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
        p_dep_surface = np.array([])
        p_dep_mean = p_dep_std = 0.0
        n_surface = n_struct = 0

    loaded_mask = termites.loaded
    n_loaded = int(loaded_mask.sum())
    lf_snap = n_loaded / n if n > 0 else 0.0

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
        loaded_on_surface_frac = n_loaded_on_surface / n_loaded
    else:
        loaded_pdep_mean = 0.0
        n_loaded_on_surface = 0
        loaded_on_surface_frac = 0.0

    loaded_conc_snap = loaded_pdep_mean / max(p_dep_mean, 1e-12)

    # Time-averaged quantities
    lf_tavg = float(np.mean(lf_samples)) if lf_samples else lf_snap
    loaded_conc_tavg = float(np.mean(loaded_conc_samples)) if loaded_conc_samples else loaded_conc_snap
    pdep_mean_tavg = float(np.mean(pdep_mean_samples)) if pdep_mean_samples else p_dep_mean
    pdep_std_tavg = float(np.mean(pdep_std_samples)) if pdep_std_samples else p_dep_std

    # Per-sample product average (mean of lf(t) × lconc(t))
    per_sample_product_avg = float(np.mean(per_sample_ratio)) if per_sample_ratio else 0.0

    # lf trajectory: first vs last late-window sample
    lf_first = lf_samples[0] if lf_samples else lf_snap
    lf_last = lf_samples[-1] if lf_samples else lf_snap

    # Four decomposition variants
    pred_snap_snap = lf_snap * loaded_conc_snap          # (a)
    pred_snap_tavg = lf_snap * loaded_conc_tavg           # (b) Session 137
    pred_tavg_tavg = lf_tavg * loaded_conc_tavg           # (c) NEW
    pred_per_sample = per_sample_product_avg              # (d) NEW

    # Late-window observed ratio
    n_hist = len(history)
    late = history[late_start_idx:]
    late_dep = np.mean([h["deposits_this_window"] / SAMPLE for h in late]) if late else 0.0
    late_fill = np.mean([h["fill_pct"] for h in late]) if late else 0.0

    predicted_dep = n * p_dep_mean
    predicted_dep_tavg = n * pdep_mean_tavg
    ratio_observed = late_dep / max(predicted_dep, 1e-9)
    ratio_observed_tavg = late_dep / max(predicted_dep_tavg, 1e-9)

    fill_pct = 100.0 * n_struct / (size * size)
    pdep_cv = p_dep_std / max(p_dep_mean, 1e-12)

    # Errors for each variant
    def err_pct(pred, obs):
        return abs(pred - obs) / max(abs(obs), 1e-9) * 100.0

    return {
        "grid": size, "n": n, "decay": decay, "seed": seed,
        "curve_follow": curve_follow,
        "deposit_gain": deposit_gain,
        "channel": channel,
        "fill_pct": round(fill_pct, 2),
        "late_fill_pct": round(late_fill, 2),
        "late_deposits_per_step": round(late_dep, 2),
        "p_dep_mean": round(p_dep_mean, 8),
        "pdep_cv": round(pdep_cv, 6),
        "n_loaded": n_loaded,
        # lf variants
        "lf_snap": round(lf_snap, 4),
        "lf_tavg": round(lf_tavg, 4),
        "lf_first": round(lf_first, 4),
        "lf_last": round(lf_last, 4),
        "lf_trend": round(lf_last - lf_first, 4),
        # loaded_conc variants
        "loaded_conc_snap": round(loaded_conc_snap, 6),
        "loaded_conc_tavg": round(loaded_conc_tavg, 6),
        # Four decomposition predictions
        "pred_snap_snap": round(pred_snap_snap, 6),
        "pred_snap_tavg": round(pred_snap_tavg, 6),
        "pred_tavg_tavg": round(pred_tavg_tavg, 6),
        "pred_per_sample": round(pred_per_sample, 6),
        # Observed ratios
        "ratio_observed": round(ratio_observed, 6),
        "ratio_observed_tavg": round(ratio_observed_tavg, 6),
        # Errors
        "err_snap_snap": round(err_pct(pred_snap_snap, ratio_observed), 1),
        "err_snap_tavg": round(err_pct(pred_snap_tavg, ratio_observed), 1),
        "err_tavg_tavg": round(err_pct(pred_tavg_tavg, ratio_observed), 1),
        "err_per_sample": round(err_pct(pred_per_sample, ratio_observed), 1),
        # also tavg-observed error for per-sample (using tavg observed)
        "err_per_sample_tavg": round(
            err_pct(pred_per_sample, ratio_observed_tavg), 1),
        "n_late_samples": len(lf_samples),
        "n_surface": n_surface,
        "n_struct": n_struct,
        "loaded_on_surface_frac": round(loaded_on_surface_frac, 4),
    }


def selftest():
    """Verify the lf time-averaging decomposition test."""
    print("\n=== SELF-TEST ===\n")

    print("  Test 1: dpg sweep produces varying fill...")
    r1a = run_one(500, 0.002, 42, 160, 0.6, 0.05)
    r1b = run_one(500, 0.002, 42, 160, 0.6, 0.40)
    assert r1b["fill_pct"] > r1a["fill_pct"], \
        f"Higher dpg should produce higher fill: {r1a['fill_pct']}% vs {r1b['fill_pct']}%"
    print(f"    dpg=0.05 → fill={r1a['fill_pct']}%, dpg=0.40 → fill={r1b['fill_pct']}% ✓")

    print("\n  Test 2: lf varies through time (lf_trend ≠ 0)...")
    r2 = run_one(500, 0.002, 42, 160, 0.6, 0.20)
    assert abs(r2["lf_trend"]) > 0.001, \
        f"lf_trend={r2['lf_trend']} should be non-zero (lf varies)"
    print(f"    lf_first={r2['lf_first']:.4f} lf_last={r2['lf_last']:.4f} "
          f"trend={r2['lf_trend']:.4f} ✓")

    print("\n  Test 3: determinism (dpg=0.20, cf=0.6, seed=42)...")
    r3a = run_one(500, 0.002, 42, 160, 0.6, 0.20)
    r3b = run_one(500, 0.002, 42, 160, 0.6, 0.20)
    det_ok = (r3a["fill_pct"] == r3b["fill_pct"] and
              r3a["lf_snap"] == r3b["lf_snap"] and
              r3a["lf_tavg"] == r3b["lf_tavg"] and
              r3a["loaded_conc_snap"] == r3b["loaded_conc_snap"] and
              r3a["loaded_conc_tavg"] == r3b["loaded_conc_tavg"] and
              r3a["ratio_observed"] == r3b["ratio_observed"] and
              r3a["pred_tavg_tavg"] == r3b["pred_tavg_tavg"] and
              r3a["pred_per_sample"] == r3b["pred_per_sample"])
    print(f"    deterministic = {det_ok}")
    assert det_ok

    print("\n  Test 4: zero coupling (dpg=0, cf=0) — ratio ≈ 1...")
    r4 = run_one(500, 0.002, 42, 160, 0.0, 0.0)
    assert abs(r4["ratio_observed"] - 1.0) < 0.15, \
        f"ratio={r4['ratio_observed']:.4f} should be ≈ 1.0"
    print(f"    ratio={r4['ratio_observed']:.4f} ✓")

    print("\n  Test 5: per-sample product ≠ snap×snap (different time info)...")
    r5 = run_one(500, 0.002, 42, 160, 0.6, 0.20)
    assert r5["pred_per_sample"] != r5["pred_snap_snap"], \
        "per-sample product should differ from snap×snap"
    print(f"    per_sample={r5['pred_per_sample']:.4f} vs "
          f"snap_snap={r5['pred_snap_snap']:.4f} ✓")

    print("\n=== ALL SELF-TESTS PASSED ===\n")
    return True


def main():
    t0 = time.time()
    print("=" * 90)
    print("LF TIME-AVERAGING DECOMPOSITION — the 92nd mechanism (#330)")
    print("Does time-averaging BOTH lf and loaded_conc reduce the error?")
    print("=" * 90)

    selftest()

    all_results = []

    # dpg sweep (fix cf=0.6)
    print(f"\n--- dpg sweep (cf={CF_FIXED}, vary dpg) ---")
    print(f"    {len(DPG_SWEEP)} values × {len(SEEDS)} seeds = "
          f"{len(DPG_SWEEP) * len(SEEDS)} runs\n")
    for dpg in DPG_SWEEP:
        for seed in SEEDS:
            r = run_one(500, 0.002, seed, 160, CF_FIXED, dpg)
            all_results.append(r)
            print(f"  dpg={dpg:.2f} s={seed}: fill={r['fill_pct']:>5.1f}%  "
                  f"ratio={r['ratio_observed']:.4f}  "
                  f"lf_s={r['lf_snap']:.3f} lf_t={r['lf_tavg']:.3f}  "
                  f"lc_s={r['loaded_conc_snap']:.4f} "
                  f"lc_t={r['loaded_conc_tavg']:.4f}  "
                  f"E[s]={r['err_snap_snap']:>4.1f}% "
                  f"E[st]={r['err_snap_tavg']:>4.1f}% "
                  f"E[tt]={r['err_tavg_tavg']:>4.1f}% "
                  f"E[ps]={r['err_per_sample']:>4.1f}%")

    # No-curvature control
    print(f"\n--- no-curvature control (cf=0, 2 seeds) ---\n")
    no_curve_results = []
    for seed in [42, 999]:
        r = run_one(500, 0.002, seed, 160, 0.0, 0.20,
                    channel="none")
        no_curve_results.append(r)
        print(f"  no-curve s={seed}: fill={r['fill_pct']:>5.1f}%  "
              f"ratio={r['ratio_observed']:.4f}  "
              f"E[s]={r['err_snap_snap']:>4.1f}% "
              f"E[tt]={r['err_tavg_tavg']:>4.1f}% "
              f"E[ps]={r['err_per_sample']:>4.1f}%")

    # Determinism
    print("\n--- Determinism check ---")
    r1 = run_one(500, 0.002, 42, 160, CF_FIXED, 0.20)
    r2 = run_one(500, 0.002, 42, 160, CF_FIXED, 0.20)
    det_ok = (r1["fill_pct"] == r2["fill_pct"] and
              r1["lf_tavg"] == r2["lf_tavg"] and
              r1["loaded_conc_tavg"] == r2["loaded_conc_tavg"] and
              r1["ratio_observed"] == r2["ratio_observed"] and
              r1["pred_tavg_tavg"] == r2["pred_tavg_tavg"] and
              r1["pred_per_sample"] == r2["pred_per_sample"])
    print(f"  dpg=0.20 cf={CF_FIXED} s=42: deterministic = {det_ok}")

    # Aggregate per dpg
    print("\n\n=== AGGREGATED RESULTS (mean over 4 seeds) ===\n")
    dpg_agg = {}
    for dpg in DPG_SWEEP:
        runs = [r for r in all_results if r["deposit_gain"] == dpg]
        if not runs:
            continue
        mean_fill = np.mean([r["fill_pct"] for r in runs])
        mean_ratio = np.mean([r["ratio_observed"] for r in runs])
        mean_lf_s = np.mean([r["lf_snap"] for r in runs])
        mean_lf_t = np.mean([r["lf_tavg"] for r in runs])
        mean_lc_s = np.mean([r["loaded_conc_snap"] for r in runs])
        mean_lc_t = np.mean([r["loaded_conc_tavg"] for r in runs])
        mean_err_ss = np.mean([r["err_snap_snap"] for r in runs])
        mean_err_st = np.mean([r["err_snap_tavg"] for r in runs])
        mean_err_tt = np.mean([r["err_tavg_tavg"] for r in runs])
        mean_err_ps = np.mean([r["err_per_sample"] for r in runs])

        # lf trend
        mean_lf_trend = np.mean([r["lf_trend"] for r in runs])

        dpg_agg[f"{dpg}"] = {
            "deposit_gain": dpg, "curve_follow": CF_FIXED,
            "mean_fill": round(float(mean_fill), 2),
            "mean_ratio": round(float(mean_ratio), 4),
            "mean_lf_snap": round(float(mean_lf_s), 4),
            "mean_lf_tavg": round(float(mean_lf_t), 4),
            "mean_lf_trend": round(float(mean_lf_trend), 4),
            "mean_loaded_conc_snap": round(float(mean_lc_s), 4),
            "mean_loaded_conc_tavg": round(float(mean_lc_t), 4),
            "mean_err_snap_snap_pct": round(float(mean_err_ss), 1),
            "mean_err_snap_tavg_pct": round(float(mean_err_st), 1),
            "mean_err_tavg_tavg_pct": round(float(mean_err_tt), 1),
            "mean_err_per_sample_pct": round(float(mean_err_ps), 1),
            "n_runs": len(runs),
        }
        print(f"  dpg={dpg:.2f}: fill={mean_fill:.1f}%  "
              f"ratio={mean_ratio:.4f}  "
              f"lf_s={mean_lf_s:.3f} lf_t={mean_lf_t:.3f} "
              f"(trend={mean_lf_trend:+.4f})  "
              f"lc_s={mean_lc_s:.4f} lc_t={mean_lc_t:.4f}  "
              f"E[s×s]={mean_err_ss:.1f}% "
              f"E[s×t]={mean_err_st:.1f}% "
              f"E[t×t]={mean_err_tt:.1f}% "
              f"E[ps]={mean_err_ps:.1f}%")

    # Overall decomposition quality
    all_ss = [r["err_snap_snap"] for r in all_results]
    all_st = [r["err_snap_tavg"] for r in all_results]
    all_tt = [r["err_tavg_tavg"] for r in all_results]
    all_ps = [r["err_per_sample"] for r in all_results]

    print(f"\n\n=== OVERALL DECOMPOSITION ERROR (mean over {len(all_results)} runs) ===\n")
    print(f"  (a) lf_snap × lconc_snap:       {np.mean(all_ss):5.1f}%")
    print(f"  (b) lf_snap × lconc_tavg:       {np.mean(all_st):5.1f}%  (Session 137)")
    print(f"  (c) lf_tavg × lconc_tavg:       {np.mean(all_tt):5.1f}%  (NEW)")
    print(f"  (d) mean[lf(t) × lconc(t)]:    {np.mean(all_ps):5.1f}%  (NEW)")

    # Correlations
    ratio_obs = np.array([r["ratio_observed"] for r in all_results])
    pred_ss = np.array([r["pred_snap_snap"] for r in all_results])
    pred_tt = np.array([r["pred_tavg_tavg"] for r in all_results])
    pred_ps = np.array([r["pred_per_sample"] for r in all_results])

    def safe_corr(x, y):
        if len(x) < 3 or np.std(x) < 1e-12 or np.std(y) < 1e-12:
            return float('nan')
        return float(np.corrcoef(x, y)[0, 1])

    print(f"\n  Correlations (pred vs observed):")
    print(f"    (a) snap×snap:  r = {safe_corr(pred_ss, ratio_obs):+.4f}")
    print(f"    (c) tavg×tavg:   r = {safe_corr(pred_tt, ratio_obs):+.4f}")
    print(f"    (d) per-sample:  r = {safe_corr(pred_ps, ratio_obs):+.4f}")

    # lf trajectory analysis
    print(f"\n\n=== LF TRAJECTORY ANALYSIS ===\n")
    lf_snaps = np.array([r["lf_snap"] for r in all_results])
    lf_tavgs = np.array([r["lf_tavg"] for r in all_results])
    lf_trends = np.array([r["lf_trend"] for r in all_results])
    print(f"  lf_snap mean = {np.mean(lf_snaps):.4f}  "
          f"lf_tavg mean = {np.mean(lf_tavgs):.4f}  "
          f"(diff = {np.mean(lf_tavgs - lf_snaps):+.4f})")
    print(f"  lf_trend mean = {np.mean(lf_trends):+.4f}  "
          f"(lf {'decreases' if np.mean(lf_trends) < 0 else 'increases'} "
          f"through late window)")
    print(f"  lf_snap vs lf_tavg: r = {safe_corr(lf_snaps, lf_tavgs):+.4f}")

    # Summary
    elapsed = time.time() - t0
    summary = {
        "description": "LF time-averaging decomposition — does time-averaging "
                       "both lf and loaded_conc reduce the decomposition error?",
        "date": "2026-12-18",
        "queued_topics": [330],
        "mechanism": 92,
        "hypothesis": "Time-averaging both lf and loaded_conc reduces the "
                      "decomposition error because both are measured on the "
                      "same time scale. The per-sample product mean[lf(t)×"
                      "lconc(t)] should be the best predictor if the "
                      "decomposition is exact at each time-point.",
        "per_run": [
            {
                "deposit_gain": r["deposit_gain"],
                "seed": r["seed"],
                "fill_pct": r["fill_pct"],
                "ratio_observed": r["ratio_observed"],
                "lf_snap": r["lf_snap"],
                "lf_tavg": r["lf_tavg"],
                "lf_trend": r["lf_trend"],
                "loaded_conc_snap": r["loaded_conc_snap"],
                "loaded_conc_tavg": r["loaded_conc_tavg"],
                "pred_snap_snap": r["pred_snap_snap"],
                "pred_snap_tavg": r["pred_snap_tavg"],
                "pred_tavg_tavg": r["pred_tavg_tavg"],
                "pred_per_sample": r["pred_per_sample"],
                "err_snap_snap": r["err_snap_snap"],
                "err_snap_tavg": r["err_snap_tavg"],
                "err_tavg_tavg": r["err_tavg_tavg"],
                "err_per_sample": r["err_per_sample"],
                "n_late_samples": r["n_late_samples"],
            }
            for r in all_results
        ],
        "no_curve_control": [
            {
                "seed": r["seed"],
                "fill_pct": r["fill_pct"],
                "ratio_observed": r["ratio_observed"],
                "err_snap_snap": r["err_snap_snap"],
                "err_tavg_tavg": r["err_tavg_tavg"],
                "err_per_sample": r["err_per_sample"],
            }
            for r in no_curve_results
        ],
        "dpg_aggregated": dpg_agg,
        "overall": {
            "mean_err_snap_snap_pct": round(float(np.mean(all_ss)), 1),
            "mean_err_snap_tavg_pct": round(float(np.mean(all_st)), 1),
            "mean_err_tavg_tavg_pct": round(float(np.mean(all_tt)), 1),
            "mean_err_per_sample_pct": round(float(np.mean(all_ps)), 1),
            "r_snap_snap": round(safe_corr(pred_ss, ratio_obs), 4),
            "r_tavg_tavg": round(safe_corr(pred_tt, ratio_obs), 4),
            "r_per_sample": round(safe_corr(pred_ps, ratio_obs), 4),
            "lf_snap_mean": round(float(np.mean(lf_snaps)), 4),
            "lf_tavg_mean": round(float(np.mean(lf_tavgs)), 4),
            "lf_trend_mean": round(float(np.mean(lf_trends)), 4),
            "lf_snap_tavg_corr": round(safe_corr(lf_snaps, lf_tavgs), 4),
        },
        "determinism": {"deterministic": bool(det_ok)},
        "elapsed_seconds": round(elapsed, 1),
        "n_runs": len(all_results),
    }

    out_path = os.path.join(SIM14_DIR, "output", "lf_timeavg_decomposition.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\n\nSaved to {out_path}")
    print(f"Elapsed: {elapsed:.1f}s")
    print(f"Total runs: {len(all_results)}")

    return summary, elapsed


if __name__ == "__main__":
    main()
