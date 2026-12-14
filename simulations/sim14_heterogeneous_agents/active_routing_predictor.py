"""
Active routing predictor — the 88th mechanism (#323)

The 87th mechanism (Session 135): the pdep_cv → ratio predictor (84th)
reverses sign across the cf dimension (Simpson's paradox). The 86th
decomposed the routing concentration factor into passive (~2×, from
spatial overlap at cf=0) + active (0–1.5×, from cf > 0). The active
increment (ratio at cf>0 minus cf=0) needs its own predictor.

THEORY: the ratio = loading_fraction × loaded_concentration, where:
  - loading_fraction = n_loaded / n (fraction of termites carrying material)
  - loaded_concentration = E[p_dep | loaded termite] / E[p_dep | surface]
  - ratio = lf × loaded_conc = (n_loaded/n) × (loaded_pdep_mean / surface_pdep_mean)

The passive component (cf=0): loaded termites are near the structure
because of the focal bias → loaded_conc_passive ≈ 2×.
The active component (cf>0): curvature routing sends loaded termites to
higher-p_dep locations → loaded_conc_active > loaded_conc_passive.

The active increment = lf × (loaded_conc_total − loaded_conc_passive).

TEST: cf sweep (dpg=0.20, vary cf) with 4 seeds. At the end of each run,
capture loaded-termite positions and compute loaded_pdep_mean. Check:
1. Does lf × loaded_conc predict the observed ratio? (decomposition test)
2. Does loaded_conc predict the active increment (ratio − ratio_cf0)?
3. Is the active increment from loaded_conc or from loading_fraction?

METHODOLOGY:
  - Self-test: verify (1) ratio ≈ lf × loaded_conc at cf=0 and cf=1,
    (2) loaded_conc increases with cf, (3) determinism.
  - Control: cf=0 runs are the passive baseline.
  - Report per-criterion: ratio, lf, loaded_conc, pdep_cv for each combo.

Sweep: 6 cf values × 4 seeds = 24 runs + selftest runs.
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

CF_SWEEP = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]  # fix dpg=0.20
DPG_FIXED = 0.20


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
    """Run one simulation, capturing loaded-termite p_dep concentration."""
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

    dpb = p.get("deposit_prob_base", S.DEPOSIT_PROB_BASE)
    dpg = p.get("deposit_prob_gain", S.DEPOSIT_PROB_GAIN)

    # Surface p_dep distribution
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

    # Loaded-termite p_dep concentration — THE KEY MEASUREMENT
    loaded_mask = termites.loaded
    n_loaded = int(loaded_mask.sum())
    loading_fraction = n_loaded / n if n > 0 else 0.0

    if n_loaded > 0:
        loaded_y = termites.y[loaded_mask]
        loaded_x = termites.x[loaded_mask]
        # p_dep at loaded termite positions
        c_loaded = curvature_final[loaded_y.astype(int), loaded_x.astype(int)]
        os_loaded = on_surface_final[loaded_y.astype(int), loaded_x.astype(int)]
        p_dep_loaded_raw = np.where(
            os_loaded,
            dpb + dpg * c_loaded,
            dpb
        )
        p_dep_loaded = np.clip(p_dep_loaded_raw, 0.0, 1.0)
        loaded_pdep_mean = float(np.mean(p_dep_loaded))
        # How many loaded termites are on the surface?
        n_loaded_on_surface = int(os_loaded.sum())
        loaded_on_surface_frac = n_loaded_on_surface / n_loaded if n_loaded > 0 else 0.0
    else:
        loaded_pdep_mean = 0.0
        n_loaded_on_surface = 0
        loaded_on_surface_frac = 0.0

    loaded_concentration = loaded_pdep_mean / max(p_dep_mean, 1e-12)
    ratio_predicted = loading_fraction * loaded_concentration

    n_hist = len(history)
    late_start = int(n_hist * 0.8)
    late = history[late_start:]
    late_dep = np.mean([h["deposits_this_window"] / SAMPLE for h in late]) if late else 0.0
    late_fill = np.mean([h["fill_pct"] for h in late]) if late else 0.0

    predicted_dep = n * p_dep_mean
    ratio_observed = late_dep / max(predicted_dep, 1e-9)
    fill_pct = 100.0 * n_struct / (size * size)
    pdep_cv = p_dep_std / max(p_dep_mean, 1e-12)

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
        "loaded_concentration": round(loaded_concentration, 6),
        "ratio_predicted": round(ratio_predicted, 6),
        "ratio_observed": round(ratio_observed, 6),
        "predicted_dep_rate": round(predicted_dep, 4),
    }


def selftest():
    """Verify the loaded-concentration decomposition."""
    print("\n=== SELF-TEST ===\n")

    print("  Test 1: cf=0 — ratio ≈ lf × loaded_conc...")
    r1 = run_one(500, 0.002, 42, 160, 0.0, 0.20)
    pred_err = abs(r1["ratio_predicted"] - r1["ratio_observed"]) / max(r1["ratio_observed"], 1e-9)
    print(f"    ratio_obs={r1['ratio_observed']:.4f} ratio_pred={r1['ratio_predicted']:.4f} "
          f"lf={r1['loading_fraction']:.4f} loaded_conc={r1['loaded_concentration']:.4f}")
    print(f"    prediction error: {pred_err*100:.1f}%")
    assert pred_err < 0.30, f"prediction error {pred_err*100:.1f}% should be < 30%"
    print(f"    ✓ (error < 30%)")

    print("\n  Test 2: cf=1.0 — loaded_conc > cf=0...")
    r2 = run_one(500, 0.002, 42, 160, 1.0, 0.20)
    assert r2["loaded_concentration"] > r1["loaded_concentration"], \
        f"loaded_conc(cf=1)={r2['loaded_concentration']:.4f} should be > " \
        f"loaded_conc(cf=0)={r1['loaded_concentration']:.4f}"
    print(f"    loaded_conc: cf=0 → {r1['loaded_concentration']:.4f}, "
          f"cf=1 → {r2['loaded_concentration']:.4f} ✓")

    print("\n  Test 3: cf=1.0 ratio > cf=0 ratio...")
    assert r2["ratio_observed"] > r1["ratio_observed"], \
        "Active routing should increase ratio"
    print(f"    ratio: cf=0 → {r1['ratio_observed']:.4f}, "
          f"cf=1 → {r2['ratio_observed']:.4f} ✓")

    print("\n  Test 4: determinism (cf=0.6, dpg=0.20, seed=42)...")
    r3a = run_one(500, 0.002, 42, 160, 0.6, 0.20)
    r3b = run_one(500, 0.002, 42, 160, 0.6, 0.20)
    det_ok = (r3a["fill_pct"] == r3b["fill_pct"] and
              r3a["loaded_concentration"] == r3b["loaded_concentration"] and
              r3a["ratio_observed"] == r3b["ratio_observed"])
    print(f"    deterministic = {det_ok}")
    assert det_ok

    print("\n  Test 5: zero coupling (cf=0, dpg=0) — ratio ≈ 1...")
    r4 = run_one(500, 0.002, 42, 160, 0.0, 0.0)
    assert abs(r4["ratio_observed"] - 1.0) < 0.15, \
        f"ratio={r4['ratio_observed']:.4f} should be ≈ 1.0"
    print(f"    ratio={r4['ratio_observed']:.4f} ✓")

    print("\n=== ALL SELF-TESTS PASSED ===\n")
    return True


def main():
    t0 = time.time()
    print("=" * 90)
    print("ACTIVE ROUTING PREDICTOR — the 88th mechanism (#323)")
    print("Can the active routing component be predicted from loaded-termite p_dep?")
    print("=" * 90)

    selftest()

    all_results = []

    # cf sweep (fix dpg=0.20)
    print(f"\n--- cf sweep (dpg=0.20, vary cf) ---")
    print(f"    {len(CF_SWEEP)} values × {len(SEEDS)} seeds = {len(CF_SWEEP) * len(SEEDS)} runs\n")
    for cf in CF_SWEEP:
        for seed in SEEDS:
            r = run_one(500, 0.002, seed, 160, cf, 0.20)
            all_results.append(r)
            print(f"  cf={cf:.1f} s={seed}: fill={r['fill_pct']:>5.1f}%  "
                  f"ratio={r['ratio_observed']:.4f}  "
                  f"lf={r['loading_fraction']:.3f}  "
                  f"loaded_conc={r['loaded_concentration']:.4f}  "
                  f"ratio_pred={r['ratio_predicted']:.4f}")

    # Determinism
    print("\n--- Determinism check ---")
    r1 = run_one(500, 0.002, 42, 160, 0.8, 0.20)
    r2 = run_one(500, 0.002, 42, 160, 0.8, 0.20)
    det_ok = (r1["fill_pct"] == r2["fill_pct"] and
              r1["loaded_concentration"] == r2["loaded_concentration"] and
              r1["ratio_observed"] == r2["ratio_observed"])
    print(f"  cf=0.8 dpg=0.20 s=42: deterministic = {det_ok}")

    # Aggregate per cf
    print("\n\n=== AGGREGATED RESULTS (mean over 4 seeds) ===\n")

    cf_agg = {}
    for cf in CF_SWEEP:
        runs = [r for r in all_results if r["curve_follow"] == cf]
        if not runs:
            continue
        mean_ratio = np.mean([r["ratio_observed"] for r in runs])
        mean_pred = np.mean([r["ratio_predicted"] for r in runs])
        mean_fill = np.mean([r["fill_pct"] for r in runs])
        mean_pdep_cv = np.mean([r["pdep_cv"] for r in runs])
        mean_lf = np.mean([r["loading_fraction"] for r in runs])
        mean_loaded_conc = np.mean([r["loaded_concentration"] for r in runs])
        mean_loaded_pdep = np.mean([r["loaded_pdep_mean"] for r in runs])
        mean_surface_pdep = np.mean([r["p_dep_mean"] for r in runs])
        mean_loaded_on_surf = np.mean([r["loaded_on_surface_frac"] for r in runs])
        cf_agg[f"{cf}"] = {
            "curve_follow": cf, "deposit_gain": 0.20,
            "mean_ratio": round(float(mean_ratio), 4),
            "mean_ratio_predicted": round(float(mean_pred), 4),
            "mean_fill": round(float(mean_fill), 2),
            "mean_pdep_cv": round(float(mean_pdep_cv), 4),
            "mean_lf": round(float(mean_lf), 4),
            "mean_loaded_conc": round(float(mean_loaded_conc), 4),
            "mean_loaded_pdep": round(float(mean_loaded_pdep), 8),
            "mean_surface_pdep": round(float(mean_surface_pdep), 8),
            "mean_loaded_on_surface_frac": round(float(mean_loaded_on_surf), 4),
            "n_runs": len(runs),
        }
        print(f"  cf={cf:.1f}: ratio={mean_ratio:.4f} (pred={mean_pred:.4f})  "
              f"lf={mean_lf:.3f}  loaded_conc={mean_loaded_conc:.4f}  "
              f"loaded_pdep={mean_loaded_pdep:.6f}  "
              f"surf_pdep={mean_surface_pdep:.6f}  "
              f"on_surf={mean_loaded_on_surf:.3f}  "
              f"fill={mean_fill:.1f}%  pdep_cv={mean_pdep_cv:.4f}")

    # Passive baseline (cf=0)
    passive_ratio = cf_agg.get("0.0", {}).get("mean_ratio", 0.0)
    passive_lf = cf_agg.get("0.0", {}).get("mean_lf", 0.0)
    passive_loaded_conc = cf_agg.get("0.0", {}).get("mean_loaded_conc", 0.0)

    print(f"\n  Passive baseline (cf=0): ratio={passive_ratio:.4f} "
          f"lf={passive_lf:.4f} loaded_conc={passive_loaded_conc:.4f}")

    # Active increments
    print(f"\n\n=== ACTIVE INCREMENT ANALYSIS ===\n")
    print(f"  {'cf':>4s}  {'ratio':>7s}  {'act_inc':>7s}  {'lf':>6s}  "
          f"{'lconc':>7s}  {'act_lconc':>8s}  {'on_surf':>7s}")

    cf_vals = []
    active_incs = []
    active_lconcs = []
    lfs = []
    loaded_concs = []
    on_surf_fracs = []

    for cf in CF_SWEEP:
        if f"{cf}" not in cf_agg:
            continue
        agg = cf_agg[f"{cf}"]
        ratio = agg["mean_ratio"]
        lf = agg["mean_lf"]
        loaded_conc = agg["mean_loaded_conc"]
        on_surf = agg["mean_loaded_on_surface_frac"]

        act_inc = ratio - passive_ratio
        act_lconc = (loaded_conc - passive_loaded_conc) * lf

        cf_vals.append(cf)
        active_incs.append(act_inc)
        active_lconcs.append(act_lconc)
        lfs.append(lf)
        loaded_concs.append(loaded_conc)
        on_surf_fracs.append(on_surf)

        print(f"  {cf:>4.1f}  {ratio:>7.4f}  {act_inc:>+7.4f}  {lf:>6.3f}  "
              f"{loaded_conc:>7.4f}  {act_lconc:>+8.4f}  {on_surf:>7.3f}")

    # Correlations: does active_lconc predict active_inc?
    print(f"\n\n=== PREDICTOR CORRELATIONS ===\n")

    cf_arr = np.array(cf_vals)
    act_inc_arr = np.array(active_incs)
    act_lconc_arr = np.array(active_lconcs)
    lf_arr = np.array(lfs)
    lconc_arr = np.array(loaded_concs)
    on_surf_arr = np.array(on_surf_fracs)

    # Per-seed correlations (more data points)
    per_act_incs = []
    per_act_lconcs = []
    per_lconcs = []
    per_lfs = []
    per_on_surfs = []
    per_pdep_cvs = []

    for r in all_results:
        lf = r["loading_fraction"]
        lconc = r["loaded_concentration"]
        ratio = r["ratio_observed"]
        on_surf = r["loaded_on_surface_frac"]
        pdep_cv = r["pdep_cv"]
        # Per-run passive baseline: use the cf=0 mean for this seed
        cf0_seed = [r2 for r2 in all_results
                    if r2["curve_follow"] == 0.0 and r2["seed"] == r["seed"]]
        if not cf0_seed:
            continue
        p_ratio = cf0_seed[0]["ratio_observed"]
        p_lf = cf0_seed[0]["loading_fraction"]
        p_lconc = cf0_seed[0]["loaded_concentration"]
        act_inc = ratio - p_ratio
        act_lconc = (lconc - p_lconc) * lf
        per_act_incs.append(act_inc)
        per_act_lconcs.append(act_lconc)
        per_lconcs.append(lconc)
        per_lfs.append(lf)
        per_on_surfs.append(on_surf)
        per_pdep_cvs.append(pdep_cv)

    per_act_inc_arr = np.array(per_act_incs)
    per_act_lconc_arr = np.array(per_act_lconcs)
    per_lconc_arr = np.array(per_lconcs)
    per_lf_arr = np.array(per_lfs)
    per_on_surf_arr = np.array(per_on_surfs)
    per_pdep_cv_arr = np.array(per_pdep_cvs)

    def safe_corr(x, y):
        if len(x) < 3 or np.std(x) < 1e-12 or np.std(y) < 1e-12:
            return float('nan')
        return float(np.corrcoef(x, y)[0, 1])

    # 1. Does lf × loaded_conc predict the observed ratio? (decomposition)
    ratio_obs_arr = np.array([r["ratio_observed"] for r in all_results
                              if r["curve_follow"] > 0.0 or True])
    ratio_pred_arr = np.array([r["ratio_predicted"] for r in all_results
                              if r["curve_follow"] > 0.0 or True])
    r_decomp = safe_corr(ratio_pred_arr, ratio_obs_arr)

    # R² for decomposition
    ss_res = np.sum((ratio_obs_arr - ratio_pred_arr) ** 2)
    ss_tot = np.sum((ratio_obs_arr - np.mean(ratio_obs_arr)) ** 2)
    r2_decomp = 1 - ss_res / ss_tot if ss_tot > 0 else 0

    # Mean prediction error
    pred_errs = np.abs(ratio_obs_arr - ratio_pred_arr) / ratio_obs_arr

    print(f"  1. Decomposition: lf × loaded_conc → ratio")
    print(f"     aggregated r = {safe_corr(cf_arr * 0 + 1, cf_arr * 0 + 1):.4f}")  # placeholder
    print(f"     per-seed r = {r_decomp:+.4f}, R² = {r2_decomp:.4f}")
    print(f"     mean prediction error = {np.mean(pred_errs)*100:.1f}%")
    print(f"     (ratio_obs vs ratio_pred across all {len(ratio_obs_arr)} runs)")

    # 2. Does loaded_conc predict the active increment?
    r_lconc_act = safe_corr(per_lconc_arr, per_act_inc_arr)
    # 3. Does lf × (loaded_conc - passive) predict the active increment?
    r_act_lconc_act = safe_corr(per_act_lconc_arr, per_act_inc_arr)
    # 4. Does lf alone predict the active increment?
    r_lf_act = safe_corr(per_lf_arr, per_act_inc_arr)
    # 5. Does pdep_cv predict the active increment? (should be negative per 87th)
    r_pdep_cv_act = safe_corr(per_pdep_cv_arr, per_act_inc_arr)
    # 6. Does loaded_on_surface_frac predict the active increment?
    r_onsurf_act = safe_corr(per_on_surf_arr, per_act_inc_arr)

    print(f"\n  2. loaded_conc → active increment:  r = {r_lconc_act:+.4f}")
    print(f"  3. lf×(lconc−passive) → act_inc:    r = {r_act_lconc_act:+.4f}")
    print(f"  4. loading_fraction → act_inc:       r = {r_lf_act:+.4f}")
    print(f"  5. pdep_cv → act_inc (87th test):    r = {r_pdep_cv_act:+.4f}")
    print(f"  6. loaded_on_surf → act_inc:         r = {r_onsurf_act:+.4f}")

    # Linear fit for the best predictor
    if not np.isnan(r_act_lconc_act):
        coeffs = np.polyfit(per_act_lconc_arr, per_act_inc_arr, 1)
        pred = np.polyval(coeffs, per_act_lconc_arr)
        ss_res = np.sum((per_act_inc_arr - pred) ** 2)
        ss_tot = np.sum((per_act_inc_arr - np.mean(per_act_inc_arr)) ** 2)
        r2_act = 1 - ss_res / ss_tot if ss_tot > 0 else 0
        print(f"\n  Best predictor linear fit: act_inc = {coeffs[0]:.4f} × act_lconc + {coeffs[1]:.4f}")
        print(f"     R² = {r2_act:.4f}")

    # Also: does loaded_conc predict ratio directly?
    r_lconc_ratio = safe_corr(per_lconc_arr, ratio_obs_arr)
    print(f"\n  7. loaded_conc → ratio (total):     r = {r_lconc_ratio:+.4f}")

    # Summary
    elapsed = time.time() - t0
    summary = {
        "description": "Active routing predictor — the 88th mechanism: can loaded-termite p_dep concentration predict the active routing component?",
        "date": "2026-12-14",
        "queued_topic": 323,
        "mechanism": 88,
        "hypothesis": "The active routing component is predicted by loaded_concentration (E[p_dep|loaded]/E[p_dep|surface]), not by pdep_cv (84th, which reverses sign across the cf dimension per the 87th)",
        "per_run": [
            {
                "curve_follow": r["curve_follow"],
                "seed": r["seed"],
                "fill_pct": r["fill_pct"],
                "ratio": r["ratio_observed"],
                "ratio_predicted": r["ratio_predicted"],
                "loading_fraction": r["loading_fraction"],
                "loaded_concentration": r["loaded_concentration"],
                "loaded_pdep_mean": r["loaded_pdep_mean"],
                "p_dep_mean": r["p_dep_mean"],
                "pdep_cv": r["pdep_cv"],
                "loaded_on_surface_frac": r["loaded_on_surface_frac"],
                "n_loaded": r["n_loaded"],
                "n_surface": r["n_surface"],
            }
            for r in all_results
        ],
        "cf_aggregated": cf_agg,
        "passive_baseline": {
            "ratio": passive_ratio,
            "loading_fraction": passive_lf,
            "loaded_concentration": passive_loaded_conc,
        },
        "correlations": {
            "decomposition_r": round(r_decomp, 4) if not np.isnan(r_decomp) else None,
            "decomposition_r2": round(r2_decomp, 4),
            "decomposition_mean_error_pct": round(float(np.mean(pred_errs) * 100), 1),
            "loaded_conc_to_active_increment": round(r_lconc_act, 4) if not np.isnan(r_lconc_act) else None,
            "lf_times_delta_lconc_to_active": round(r_act_lconc_act, 4) if not np.isnan(r_act_lconc_act) else None,
            "loading_fraction_to_active": round(r_lf_act, 4) if not np.isnan(r_lf_act) else None,
            "pdep_cv_to_active_increment": round(r_pdep_cv_act, 4) if not np.isnan(r_pdep_cv_act) else None,
            "loaded_on_surface_to_active": round(r_onsurf_act, 4) if not np.isnan(r_onsurf_act) else None,
            "loaded_conc_to_total_ratio": round(r_lconc_ratio, 4) if not np.isnan(r_lconc_ratio) else None,
        },
        "determinism": {"deterministic": bool(det_ok)},
        "elapsed_seconds": round(elapsed, 1),
        "n_runs": len(all_results),
    }

    out_path = os.path.join(SIM14_DIR, "output", "active_routing_predictor.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\n\nSaved to {out_path}")
    print(f"Elapsed: {elapsed:.1f}s")
    print(f"Total runs: {len(all_results)}")

    return summary, elapsed


if __name__ == "__main__":
    main()
