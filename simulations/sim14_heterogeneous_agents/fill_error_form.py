"""
Fill-dependent decomposition error — the 90th mechanism (#328)

Session 137 (the 89th mechanism) found the decomposition error grows
monotonically with fill: 4.3% at 2% fill → 19.0% at 21% fill. What is the
functional form? Does it diverge near the 30th ceiling (~42% fill)?

THIS SCRIPT: extend the dpg sweep to higher values (0.05–1.2) to span fill
from ~2% to ~42%. At each dpg, measure the decomposition error (snapshot
and time-averaged) and fit the error vs fill to:
  (a) linear:      err = a + b*fill
  (b) quadratic:   err = a + b*fill + c*fill²
  (c) power law:   err = a * fill^b
  (d) divergence:  err = a / (fill_ceiling - fill)  (diverges at ceiling)
  (e) log:         err = a + b*log(fill)

The key question: does the error diverge near ~42% fill (the 30th ceiling),
or does it grow smoothly? If it diverges, the decomposition is a mean-field
approximation that breaks down at the compactness phase transition.

Also: measure the component count (lc, rc) at each fill to confirm the 30th
ceiling is the over-splitting threshold (lc/rc > 5) in this parameter regime.

METHODOLOGY:
  - Self-test: verify dpg sweep produces varying fill, determinism, zero
    coupling.
  - Control: no-curvature runs (channel="none") at matched fill — does the
    error differ with vs without curvature routing?
  - Report per-dpg: fill, ratio, lf, loaded_conc, error, component count.

Sweep: 8 dpg values × 4 seeds = 32 runs + selftest + no-curve control.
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

DPG_SWEEP = [0.05, 0.10, 0.20, 0.30, 0.40, 0.60, 0.80, 1.00, 1.20]


def make_params(n, decay, grid_size, curve_follow, deposit_gain,
                channel="curvature"):
    """Build params with given curve_follow and deposit_prob_gain."""
    p = I14.curvature_params(0.0)
    p["grid_size"] = grid_size
    p["n_termites"] = n
    p["material_decay"] = decay
    p["movement_bias"] = 0.3
    p["home_jitter"] = JITTER
    p["jitter_mode"] = "per_step"
    p["channel"] = channel
    p["steps"] = STEPS
    p["sample_every"] = SAMPLE
    p["curve_follow"] = curve_follow
    p["deposit_prob_gain"] = deposit_gain
    p["excavate_prob_gain"] = 0.60
    p["excavate_prob_base"] = 0.05
    return p


def run_one(n, decay, seed, grid_size, curve_follow, deposit_gain,
            channel="curvature"):
    """Run one simulation, capturing decomposition error + component count."""
    p = make_params(n, decay, grid_size, curve_follow, deposit_gain, channel)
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
    loaded_conc_samples = []
    pdep_mean_samples = []
    dep_acc = 0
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
        I14.field_step_hetero(field, material_by_id, p)

        if (step + 1) % sample == 0:
            sample_idx = (step + 1) // sample - 1
            n_cells = int((field.material > thr).sum())
            fill_pct = 100.0 * n_cells / (size * size)
            history.append({
                "step": step + 1,
                "fill_pct": fill_pct,
                "deposits_this_window": dep_acc,
            })
            dep_acc = 0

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
                else:
                    p_dep_mean_snap = 0.0

                loaded_mask = termites.loaded
                n_loaded = int(loaded_mask.sum())
                if n_loaded > 0 and p_dep_mean_snap > 1e-12:
                    ly = termites.y[loaded_mask].astype(int)
                    lx = termites.x[loaded_mask].astype(int)
                    c_loaded = c_snap[ly, lx]
                    os_loaded = os_snap[ly, lx]
                    p_dep_loaded_raw = np.where(
                        os_loaded, dpb + dpg * c_loaded, dpb)
                    p_dep_loaded_snap = np.clip(p_dep_loaded_raw, 0.0, 1.0)
                    loaded_pdep_mean_snap = float(np.mean(p_dep_loaded_snap))
                    loaded_conc_snap = loaded_pdep_mean_snap / max(p_dep_mean_snap, 1e-12)
                else:
                    loaded_conc_snap = 0.0
                loaded_conc_samples.append(loaded_conc_snap)
                pdep_mean_samples.append(p_dep_mean_snap)

    # Final snapshot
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
    else:
        p_dep_mean = p_dep_std = 0.0
        n_surface = 0

    n_struct = int(struct_mask.sum())
    loaded_mask = termites.loaded
    n_loaded = int(loaded_mask.sum())
    loading_fraction = n_loaded / n if n > 0 else 0.0

    if n_loaded > 0:
        loaded_y = termites.y[loaded_mask].astype(int)
        loaded_x = termites.x[loaded_mask].astype(int)
        c_loaded = curvature_final[loaded_y, loaded_x]
        os_loaded = on_surface_final[loaded_y, loaded_x]
        p_dep_loaded_raw = np.where(os_loaded, dpb + dpg * c_loaded, dpb)
        p_dep_loaded = np.clip(p_dep_loaded_raw, 0.0, 1.0)
        loaded_pdep_mean = float(np.mean(p_dep_loaded))
    else:
        loaded_pdep_mean = 0.0

    loaded_conc_snapshot = loaded_pdep_mean / max(p_dep_mean, 1e-12)

    if loaded_conc_samples:
        loaded_conc_timeavg = float(np.mean(loaded_conc_samples))
        pdep_mean_timeavg = float(np.mean(pdep_mean_samples))
    else:
        loaded_conc_timeavg = loaded_conc_snapshot
        pdep_mean_timeavg = p_dep_mean

    n_hist = len(history)
    late = history[late_start_idx:]
    late_dep = np.mean([h["deposits_this_window"] / SAMPLE for h in late]) if late else 0.0
    late_fill = np.mean([h["fill_pct"] for h in late]) if late else 0.0

    # Component count (left/right) — BFS connected components (Moore 8-neighbor)
    struct_2d = mat > thr
    left_struct = struct_2d[:, :mid]
    right_struct = struct_2d[:, mid:]

    def count_components(arr):
        if not arr.any():
            return 0
        visited = np.zeros_like(arr)
        count = 0
        for sy in range(arr.shape[0]):
            for sx in range(arr.shape[1]):
                if arr[sy, sx] and not visited[sy, sx]:
                    count += 1
                    stack = [(sy, sx)]
                    while stack:
                        cy, cx = stack.pop()
                        if cy < 0 or cy >= arr.shape[0] or cx < 0 or cx >= arr.shape[1]:
                            continue
                        if visited[cy, cx] or not arr[cy, cx]:
                            continue
                        visited[cy, cx] = True
                        for dy in range(-1, 2):
                            for dx in range(-1, 2):
                                stack.append((cy + dy, cx + dx))
        return count

    n_lc = count_components(left_struct)
    n_rc = count_components(right_struct)

    predicted_dep = n * p_dep_mean
    ratio_observed = late_dep / max(predicted_dep, 1e-9)
    fill_pct = 100.0 * n_struct / (size * size)
    pdep_cv = p_dep_std / max(p_dep_mean, 1e-12)

    predicted_dep_timeavg = n * pdep_mean_timeavg
    ratio_observed_timeavg = late_dep / max(predicted_dep_timeavg, 1e-9)

    ratio_predicted_snapshot = loading_fraction * loaded_conc_snapshot
    ratio_predicted_timeavg = loading_fraction * loaded_conc_timeavg

    err_snap = abs(ratio_observed - ratio_predicted_snapshot) / max(ratio_observed, 1e-9)
    err_tavg = abs(ratio_observed_timeavg - ratio_predicted_timeavg) / max(ratio_observed_timeavg, 1e-9)

    return {
        "grid": size, "n": n, "decay": decay, "seed": seed,
        "curve_follow": curve_follow,
        "deposit_gain": deposit_gain,
        "channel": channel,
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
        "loaded_conc_snapshot": round(loaded_conc_snapshot, 6),
        "loaded_conc_timeavg": round(loaded_conc_timeavg, 6),
        "ratio_observed": round(ratio_observed, 6),
        "ratio_observed_timeavg": round(ratio_observed_timeavg, 6),
        "ratio_predicted_snapshot": round(ratio_predicted_snapshot, 6),
        "ratio_predicted_timeavg": round(ratio_predicted_timeavg, 6),
        "err_snap": round(err_snap, 6),
        "err_tavg": round(err_tavg, 6),
        "n_lc": int(n_lc) if n_lc else 0,
        "n_rc": int(n_rc) if n_rc else 0,
    }


def fit_error_vs_fill(fills, errors):
    """Fit error vs fill to multiple functional forms."""
    f = np.array(fills)
    e = np.array(errors)

    results = {}

    # (a) linear: err = a + b*fill
    coeffs = np.polyfit(f, e, 1)
    pred = np.polyval(coeffs, f)
    ss_res = np.sum((e - pred) ** 2)
    ss_tot = np.sum((e - np.mean(e)) ** 2)
    r2 = 1 - ss_res / ss_tot if ss_tot > 1e-12 else 0.0
    results["linear"] = {"a": round(coeffs[1], 6), "b": round(coeffs[0], 6),
                        "R2": round(r2, 4)}

    # (b) quadratic: err = a + b*fill + c*fill²
    coeffs2 = np.polyfit(f, e, 2)
    pred2 = np.polyval(coeffs2, f)
    ss_res2 = np.sum((e - pred2) ** 2)
    r2_2 = 1 - ss_res2 / ss_tot if ss_tot > 1e-12 else 0.0
    results["quadratic"] = {"a": round(coeffs2[2], 6), "b": round(coeffs2[1], 6),
                             "c": round(coeffs2[0],  6), "R2": round(r2_2, 4)}

    # (c) power law: err = a * fill^b
    f_pos = f[f > 0]
    e_pos = e[f > 0]
    if len(f_pos) >= 3:
        log_f = np.log(f_pos)
        log_e = np.log(np.maximum(e_pos, 1e-10))
        pcoeffs = np.polyfit(log_f, log_e, 1)
        pred_p = np.exp(np.polyval(pcoeffs, log_f))
        ss_res_p = np.sum((e_pos - pred_p) ** 2)
        ss_tot_p = np.sum((e_pos - np.mean(e_pos)) ** 2)
        r2_p = 1 - ss_res_p / ss_tot_p if ss_tot_p > 1e-12 else 0.0
        results["power_law"] = {"a": round(float(np.exp(pcoeffs[1])), 6),
                                "b": round(float(pcoeffs[0]), 6),
                                "R2": round(r2_p, 4)}

    # (d) divergence: err = a / (fill_ceiling - fill)
    ceiling = 42.0
    gap = np.maximum(ceiling - f, 0.1)
    inv_gap = 1.0 / gap
    inv_gap_centered = inv_gap - np.mean(inv_gap)
    e_centered = e - np.mean(e)
    denom = np.sum(inv_gap_centered ** 2)
    if denom > 1e-12:
        a_div = np.sum(inv_gap_centered * e_centered) / denom
        pred_d = a_div * inv_gap_centered + np.mean(e)
        ss_res_d = np.sum((e - pred_d) ** 2)
        r2_d = 1 - ss_res_d / ss_tot if ss_tot > 1e-12 else 0.0
        results["divergence_at_42"] = {"a": round(float(a_div), 6),
                                        "ceiling": ceiling,
                                        "R2": round(r2_d, 4)}

    # (e) log: err = a + b*log(fill)
    log_f = np.log(np.maximum(f, 0.01))
    lcoeffs = np.polyfit(log_f, e, 1)
    pred_l = np.polyval(lcoeffs, log_f)
    ss_res_l = np.sum((e - pred_l) ** 2)
    r2_l = 1 - ss_res_l / ss_tot if ss_tot > 1e-12 else 0.0
    results["log"] = {"a": round(lcoeffs[1], 6), "b": round(lcoeffs[0], 6),
                       "R2": round(r2_l, 4)}

    return results


def selftest():
    """Verify the fill error form test."""
    print("\n=== SELF-TEST ===\n")

    print("  Test 1: dpg sweep produces varying fill...")
    r1a = run_one(500, 0.002, 42, 160, 0.6, 0.05)
    r1b = run_one(500, 0.002, 42, 160, 0.6, 1.00)
    assert r1b["fill_pct"] > r1a["fill_pct"], \
        f"Higher dpg should produce higher fill: {r1a['fill_pct']}% vs {r1b['fill_pct']}%"
    print(f"    dpg=0.05 → fill={r1a['fill_pct']:.1f}%, dpg=1.00 → fill={r1b['fill_pct']:.1f}% ✓")

    print("\n  Test 2: determinism (dpg=0.40, cf=0.6, seed=42)...")
    r2a = run_one(500, 0.002, 42, 160, 0.6, 0.40)
    r2b = run_one(500, 0.002, 42, 160, 0.6, 0.40)
    det_ok = (r2a["fill_pct"] == r2b["fill_pct"] and
              r2a["loaded_conc_snapshot"] == r2b["loaded_conc_snapshot"] and
              r2a["ratio_observed"] == r2b["ratio_observed"] and
              r2a["err_snap"] == r2b["err_snap"])
    print(f"    deterministic = {det_ok}")
    assert det_ok

    print("\n  Test 3: zero coupling (dpg=0, cf=0) — ratio ≈ 1...")
    r3 = run_one(500, 0.002, 42, 160, 0.0, 0.0)
    assert abs(r3["ratio_observed"] - 1.0) < 0.15, \
        f"ratio={r3['ratio_observed']:.4f} should be ≈ 1.0"
    print(f"    ratio={r3['ratio_observed']:.4f} ✓")

    print("\n  Test 4: error increases with fill...")
    r_low = run_one(500, 0.002, 42, 160, 0.6, 0.05)
    r_high = run_one(500, 0.002, 42, 160, 0.6, 0.80)
    assert r_high["err_snap"] >= r_low["err_snap"], \
        f"Higher fill should have ≥ error: {r_high['err_snap']:.4f} vs {r_low['err_snap']:.4f}"
    print(f"    fill={r_low['fill_pct']:.1f}% err={r_low['err_snap']:.4f} → fill={r_high['fill_pct']:.1f}% err={r_high['err_snap']:.4f} ✓")

    print("\n=== ALL SELF-TESTS PASSED ===\n")
    return True


def main():
    t0 = time.time()
    print("=" * 90)
    print("FILL-DEPENDENT DECOMPOSITION ERROR — the 90th mechanism (#328)")
    print("What is the functional form? Does it diverge near the 30th ceiling (~42%)?")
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
                  f"ratio={r['ratio_observed']:.4f}  lf={r['loading_fraction']:.3f}  "
                  f"lconc={r['loaded_conc_timeavg']:.4f}  "
                  f"err_snap={r['err_snap']*100:.1f}%  "
                  f"lc={r['n_lc']} rc={r['n_rc']}")

    # No-curvature control at 3 fill levels
    print(f"\n--- no-curvature control (channel='none') ---")
    no_curve_results = []
    for dpg_ctl in [0.20, 0.60, 1.00]:
        for seed in SEEDS:
            r = run_one(500, 0.002, seed, 160, CF_FIXED, dpg_ctl, channel="none")
            no_curve_results.append(r)
            print(f"  dpg={dpg_ctl:.2f} s={seed}: fill={r['fill_pct']:>5.1f}%  "
                  f"ratio={r['ratio_observed']:.4f}  "
                  f"err_snap={r['err_snap']*100:.1f}%  "
                  f"lc={r['n_lc']} rc={r['n_rc']}")

    # Determinism
    print("\n--- Determinism check ---")
    r1 = run_one(500, 0.002, 42, 160, CF_FIXED, 0.60)
    r2 = run_one(500, 0.002, 42, 160, CF_FIXED, 0.60)
    det_ok = (r1["fill_pct"] == r2["fill_pct"] and
              r1["loaded_conc_snapshot"] == r2["loaded_conc_snapshot"] and
              r1["ratio_observed"] == r2["ratio_observed"] and
              r1["err_snap"] == r2["err_snap"])
    print(f"  dpg=0.60 cf={CF_FIXED} s=42: deterministic = {det_ok}")

    # Aggregate per dpg
    print("\n\n=== AGGREGATED RESULTS (mean over 4 seeds) ===\n")
    dpg_agg = {}
    for dpg in DPG_SWEEP:
        runs = [r for r in all_results if r["deposit_gain"] == dpg]
        if not runs:
            continue
        mean_fill = np.mean([r["fill_pct"] for r in runs])
        mean_ratio = np.mean([r["ratio_observed"] for r in runs])
        mean_lf = np.mean([r["loading_fraction"] for r in runs])
        mean_lconc = np.mean([r["loaded_conc_timeavg"] for r in runs])
        mean_err_snap = np.mean([r["err_snap"] for r in runs])
        mean_err_tavg = np.mean([r["err_tavg"] for r in runs])
        mean_lc = np.mean([r["n_lc"] for r in runs])
        mean_rc = np.mean([r["n_rc"] for r in runs])

        dpg_agg[f"{dpg}"] = {
            "deposit_gain": dpg, "curve_follow": CF_FIXED,
            "mean_fill": round(float(mean_fill), 2),
            "mean_ratio": round(float(mean_ratio), 4),
            "mean_lf": round(float(mean_lf), 4),
            "mean_loaded_conc": round(float(mean_lconc), 4),
            "mean_err_snap_pct": round(float(mean_err_snap * 100), 1),
            "mean_err_tavg_pct": round(float(mean_err_tavg * 100), 1),
            "mean_lc": round(float(mean_lc), 1),
            "mean_rc": round(float(mean_rc), 1),
            "n_runs": len(runs),
        }
        print(f"  dpg={dpg:.2f}: fill={mean_fill:>5.1f}%  ratio={mean_ratio:.4f}  "
              f"lf={mean_lf:.3f}  lconc={mean_lconc:.4f}  "
              f"err_snap={mean_err_snap*100:.1f}%  err_tavg={mean_err_tavg*100:.1f}%  "
              f"lc={mean_lc:.1f} rc={mean_rc:.1f}")

    # Fit error vs fill (snapshot)
    fills = [dpg_agg[k]["mean_fill"] for k in sorted(dpg_agg, key=float)]
    errs_snap = [dpg_agg[k]["mean_err_snap_pct"] for k in sorted(dpg_agg, key=float)]
    errs_tavg = [dpg_agg[k]["mean_err_tavg_pct"] for k in sorted(dpg_agg, key=float)]

    print("\n\n=== ERROR vs FILL FITS (snapshot) ===\n")
    fits_snap = fit_error_vs_fill(fills, errs_snap)
    for name, params in fits_snap.items():
        print(f"  {name:20s}: R² = {params['R2']:.4f}  {params}")

    print("\n=== ERROR vs FILL FITS (time-averaged) ===\n")
    fits_tavg = fit_error_vs_fill(fills, errs_tavg)
    for name, params in fits_tavg.items():
        print(f"  {name:20s}: R² = {params['R2']:.4f}  {params}")

    # No-curve control aggregate
    print("\n\n=== NO-CURVATURE CONTROL (mean over 4 seeds) ===\n")
    no_curve_agg = {}
    for dpg_ctl in [0.20, 0.60, 1.00]:
        runs = [r for r in no_curve_results if r["deposit_gain"] == dpg_ctl]
        mean_fill = np.mean([r["fill_pct"] for r in runs])
        mean_err = np.mean([r["err_snap"] for r in runs])
        mean_lc = np.mean([r["n_lc"] for r in runs])
        mean_rc = np.mean([r["n_rc"] for r in runs])
        no_curve_agg[f"{dpg_ctl}"] = {
            "mean_fill": round(float(mean_fill), 2),
            "mean_err_snap_pct": round(float(mean_err * 100), 1),
            "mean_lc": round(float(mean_lc), 1),
            "mean_rc": round(float(mean_rc), 1),
        }
        print(f"  dpg={dpg_ctl:.2f}: fill={mean_fill:.1f}%  err_snap={mean_err*100:.1f}%  "
              f"lc={mean_lc:.1f} rc={mean_rc:.1f}")

    # Summary
    elapsed = time.time() - t0
    summary = {
        "description": "Fill-dependent decomposition error — the 90th mechanism (#328). What is the functional form? Does it diverge near the 30th ceiling (~42%)?",
        "date": "2026-12-16",
        "queued_topics": [328],
        "mechanism": 90,
        "hypothesis": "The decomposition error grows with fill. The functional form is: (a) linear, (b) quadratic, (c) power law, (d) divergence at ~42%, or (e) log. If it diverges near the 30th ceiling (~42% fill), the decomposition is a mean-field approximation that breaks down at the compactness phase transition.",
        "per_run": all_results,
        "no_curve_control": no_curve_results,
        "dpg_aggregated": dpg_agg,
        "error_fits_snapshot": fits_snap,
        "error_fits_timeavg": fits_tavg,
        "no_curve_aggregated": no_curve_agg,
        "determinism": {"deterministic": bool(det_ok)},
        "elapsed_seconds": round(elapsed, 1),
        "n_runs": len(all_results),
        "n_control_runs": len(no_curve_results),
    }

    out_path = os.path.join(SIM14_DIR, "output", "fill_error_form.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\n\nSaved to {out_path}")
    print(f"Elapsed: {elapsed:.1f}s")
    print(f"Total runs: {len(all_results)} + {len(no_curve_results)} control = {len(all_results) + len(no_curve_results)}")

    return summary, elapsed


if __name__ == "__main__":
    main()
