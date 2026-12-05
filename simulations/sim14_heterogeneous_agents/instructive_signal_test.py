"""
Instructive/permissive signal distinction test (#317) — Session 130

THE 79th MECHANISM (Session 128): the curvature channel regularizes the
focal bias's modulation of fill. Without curvature: ratio fill(0.5)/fill(0.3)
sign-reverses (>1 at low n, <1 at high n; crossover n≈1154). With curvature:
ratio always < 1.

THE 80th MECHANISM (Session 129): curvature routes deposits to the surface
area (∝ √n) instead of the total area (∝ n), converting fill from ∝ n^1.0
to ∝ n^0.28.

THE QUESTION (#317): is the regularization specific to curvature (the
Laplacian), or does ANY instructive signal that routes deposits to the
surface regularize?

THE TEST: replace the curvature field with two alternative signals:
  1. EDGE (gradient magnitude): high at material transitions = the structure
     surface. Routes deposits to the surface, like curvature. Prediction:
     regularizes (ratio always < 1).
  2. DENSITY (smoothed material): high in the structure interior. Routes
     deposits to the interior, OPPOSITE of surface routing. Prediction:
     does NOT regularize (sign reversal persists).

Both signals are non-negative, so the c<0 excavation branch never fires —
no curvature-driven excavation. The deposit routing (p_dep = base + gain*c)
and movement routing (follow signal uphill/downhill) are the test variables.

METHODOLOGY: no boundary (hetero, g=0). 4 n values × 4 seeds × 2 biases ×
3 signals = 96 runs. 1000 steps. Determinism verified.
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
JITTER = 10.0
SEEDS = [42, 123, 256, 999]
STEPS = 1000
SAMPLE_EVERY = 25

COMBOS = [
    (500, 0.002),
    (1000, 0.002),
    (1500, 0.002),
    (2500, 0.002),
]
BIASES = [0.3, 0.5]
SIGNALS = ["nocurve", "edge", "density"]

_original_compute_curvature = S.compute_curvature


def _smooth(arr, passes=3, rate=0.2):
    """Light diffusion smoothing (same kernel as sim09)."""
    s = arr.copy()
    for _ in range(passes):
        s = (1 - rate) * s + rate * 0.25 * (
            np.roll(s, 1, 0) + np.roll(s, -1, 0) +
            np.roll(s, 1, 1) + np.roll(s, -1, 1))
    return s


def compute_edge_signal(field, params):
    """Gradient-magnitude signal: high at material transitions (surface).

    The gradient magnitude of the smoothed material field is high where
    material transitions from 0 to positive — the structure edge. Zero
    in the interior (flat) and on bare ground (flat zero). This routes
    deposits to the surface, like the Laplacian (curvature), but via a
    different mathematical object.
    """
    mat = field.material
    smooth = _smooth(mat)
    gy = (np.roll(smooth, -1, 0) - np.roll(smooth, 1, 0)) / 2.0
    gx = (np.roll(smooth, -1, 1) - np.roll(smooth, 1, 1)) / 2.0
    grad_mag = np.sqrt(gy**2 + gx**2)
    return grad_mag  # non-negative: high at edges, zero elsewhere


def compute_density_signal(field, params):
    """Density signal: high in the structure interior.

    The smoothed material field, normalized to [0, 1]. High where material
    is dense (interior), low at edges, zero on bare ground. Routes deposits
    to the interior — the OPPOSITE of surface routing.
    """
    mat = field.material
    smooth = _smooth(mat)
    max_val = max(float(smooth.max()), 1e-9)
    return smooth / max_val  # [0, 1]: high in interior, zero on bare ground


def make_curvature_proxy(signal_type):
    if signal_type == "curvature":
        return _original_compute_curvature
    elif signal_type == "edge":
        return compute_edge_signal
    elif signal_type == "density":
        return compute_density_signal
    else:
        raise ValueError(f"Unknown signal type: {signal_type}")


def make_params(n_termites, decay, bias, signal_type):
    """Params for the instructive signal test."""
    p = I14.curvature_params(0.0)
    p["grid_size"] = GRID
    p["n_termites"] = n_termites
    p["material_decay"] = decay
    p["movement_bias"] = bias
    p["home_jitter"] = JITTER
    p["jitter_mode"] = "per_step"
    p["channel"] = "curvature"
    p["steps"] = STEPS
    p["sample_every"] = SAMPLE_EVERY

    if signal_type == "nocurve":
        # No routing: curve_follow=0, deposit_prob_gain=0, excavate_prob_gain=0
        p["curve_follow"] = 0.0
        p["deposit_prob_gain"] = 0.0
        p["excavate_prob_gain"] = 0.0
    else:
        # Routing ON with the alternative signal
        p["curve_follow"] = 0.6
        p["deposit_prob_gain"] = 0.85
        p["excavate_prob_gain"] = 0.60
        p["excavate_prob_base"] = 0.05

    return p


def run_one(n, decay, bias, seed, signal_type):
    """Run one simulation and return fill + diagnostics."""
    p = make_params(n, decay, bias, signal_type)

    if signal_type == "nocurve":
        r = I14.run_two_region_hetero(p, seed=seed, n_seeds=2, mode="hetero")
    else:
        proxy = make_curvature_proxy(signal_type)
        original = S.compute_curvature
        S.compute_curvature = proxy
        try:
            r = I14.run_two_region_hetero(p, seed=seed, n_seeds=2, mode="hetero")
        finally:
            S.compute_curvature = original

    s = r["summary"]
    cells = s["final_n_structure_cells"]
    fill = 100.0 * cells / (GRID * GRID)
    return {
        "n": n, "decay": decay, "bias": bias, "seed": seed,
        "signal": signal_type, "cells": cells,
        "fill_pct": round(fill, 2), "h7": s["crossed_h7"],
    }


def main():
    t0 = time.time()
    all_results = []

    print("=" * 70)
    print("Instructive Signal Test (#317) — Session 130")
    print("=" * 70)
    print(f"Grid={GRID}, Steps={STEPS}, Seeds={SEEDS}")
    print(f"Total runs: {len(COMBOS)*len(SEEDS)*len(BIASES)*len(SIGNALS)}")

    for signal_type in SIGNALS:
        print(f"\n--- Signal: {signal_type} ---")
        for n, decay in COMBOS:
            for bias in BIASES:
                for seed in SEEDS:
                    r = run_one(n, decay, bias, seed, signal_type)
                    all_results.append(r)
            bias3 = [r for r in all_results if r["signal"] == signal_type and
                     r["n"] == n and r["decay"] == decay and r["bias"] == 0.3]
            bias5 = [r for r in all_results if r["signal"] == signal_type and
                     r["n"] == n and r["decay"] == decay and r["bias"] == 0.5]
            fill3 = np.mean([r["fill_pct"] for r in bias3])
            fill5 = np.mean([r["fill_pct"] for r in bias5])
            ratio = fill5 / fill3 if fill3 > 0 else float('inf')
            print(f"  n={n:5d} decay={decay:.3f} | "
                  f"fill(0.3)={fill3:6.2f}%  fill(0.5)={fill5:6.2f}%  "
                  f"ratio={ratio:.4f}  ({'↓' if ratio < 1 else '↑'})")

    elapsed = time.time() - t0
    print(f"\nTotal: {len(all_results)} runs in {elapsed:.0f}s")

    # Analysis
    print("\n" + "=" * 70)
    print("ANALYSIS: Bias modulation regularization per signal type")
    print("=" * 70)

    summary = {"signal_types": {}}

    for signal_type in SIGNALS:
        print(f"\n--- {signal_type} ---")
        signal_data = {"combos": [], "ratios": []}

        for n, decay in COMBOS:
            bias3 = [r for r in all_results if r["signal"] == signal_type and
                     r["n"] == n and r["decay"] == decay and r["bias"] == 0.3]
            bias5 = [r for r in all_results if r["signal"] == signal_type and
                     r["n"] == n and r["decay"] == decay and r["bias"] == 0.5]
            fill3 = np.mean([r["fill_pct"] for r in bias3])
            fill5 = np.mean([r["fill_pct"] for r in bias5])
            ratio = fill5 / fill3 if fill3 > 0 else float('inf')
            direction = "↓" if ratio < 1 else "↑"
            combo = {"n": n, "decay": decay, "fill_03": round(fill3, 2),
                     "fill_05": round(fill5, 2), "ratio": round(ratio, 4),
                     "direction": direction}
            signal_data["combos"].append(combo)
            signal_data["ratios"].append(ratio)
            print(f"  n={n:5d} | fill(0.3)={fill3:6.2f}%  "
                  f"fill(0.5)={fill5:6.2f}%  ratio={ratio:.4f}  ({direction})")

        ratios = signal_data["ratios"]
        valid = [r for r in ratios if r != float('inf')]
        sign_rev = any(r > 1 for r in valid) and any(r < 1 for r in valid)
        all_below = all(r < 1 for r in valid)
        all_above = all(r > 1 for r in valid)

        if sign_rev:
            assessment = "SIGN REVERSAL (not regularized)"
        elif all_below:
            assessment = "always < 1 (regularized — bias decreases fill)"
        elif all_above:
            assessment = "always > 1 (regularized — bias increases fill)"
        else:
            assessment = "mixed without sign reversal"

        signal_data["assessment"] = assessment
        signal_data["sign_reversal"] = sign_rev
        print(f"  → {assessment}")

        # Power-law fit (bias=0.3): fill = C × n^α
        b3 = [r for r in all_results if r["signal"] == signal_type and
              r["bias"] == 0.3]
        if len(b3) >= 4:
            ns = np.array([r["n"] for r in b3], dtype=float)
            fills = np.array([r["fill_pct"] for r in b3], dtype=float)
            mask = fills > 0.01
            if mask.sum() >= 3:
                A = np.column_stack([np.ones(mask.sum()), np.log(ns[mask])])
                y = np.log(fills[mask])
                coeffs, *_ = np.linalg.lstsq(A, y, rcond=None)
                log_C, alpha = coeffs
                ss_res = np.sum((y - A @ coeffs) ** 2)
                ss_tot = np.sum((y - np.mean(y)) ** 2)
                r2 = 1 - ss_res / ss_tot if ss_tot > 0 else 0
                pred = np.exp(A @ coeffs)
                mae = np.mean(np.abs(fills[mask] - pred))
                fit = {"C": float(np.exp(log_C)), "alpha": float(alpha),
                       "R2": float(r2), "MAE": float(mae),
                       "n_points": int(mask.sum())}
                signal_data["power_law"] = fit
                print(f"  Power law: fill = {fit['C']:.4g} × n^{fit['alpha']:.4f}"
                      f"  R²={fit['R2']:.4f}  MAE={fit['MAE']:.2f}%")

        summary["signal_types"][signal_type] = signal_data

    # Determinism
    print("\n--- Determinism check ---")
    det = {}
    for sig in SIGNALS:
        r1 = run_one(500, 0.002, 0.3, 42, sig)
        r2 = run_one(500, 0.002, 0.3, 42, sig)
        ok = r1["cells"] == r2["cells"]
        det[sig] = ok
        print(f"  {sig}: {r1['cells']} == {r2['cells']} → {'OK' if ok else 'FAIL'}")

    # Save
    output = {
        "session": 130, "topic": "#317 instructive/permissive signal test",
        "config": {"grid": GRID, "jitter": JITTER, "steps": STEPS,
                   "seeds": SEEDS, "combos": [{"n": n, "decay": d} for n, d in COMBOS],
                   "biases": BIASES, "signals": SIGNALS},
        "results": all_results, "summary": summary,
        "determinism": det, "elapsed_s": round(elapsed, 1),
    }
    os.makedirs(os.path.join(SIM14_DIR, "output"), exist_ok=True)
    out_path = os.path.join(SIM14_DIR, "output", "instructive_signal_test.json")
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)
    print(f"\nResults saved to {out_path}")
    print(f"Done. {len(all_results)} runs in {elapsed:.0f}s.")


if __name__ == "__main__":
    main()
