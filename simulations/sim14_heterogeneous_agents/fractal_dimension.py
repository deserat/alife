"""
Fractal dimension of curvature-channel equilibrium structures — queued-topic #305.

Session 122 found the fill equilibrium ∝ n^0.28 / √decay (R²=0.884), but the
self-consistent formula with 1/√A surface scaling fails (R²=−0.27) because the
curvature channel produces branched morphology, not a compact disk.

This script:
1. Runs simulations at several (n, decay) combos, extracting the final material field.
2. Computes box-counting fractal dimension D_f for each structure.
3. Measures the perimeter-area scaling (P ∝ A^(D_f/2) for fractal structures).
4. Derives the actual surface scaling exponent from D_f.
5. Re-fits the self-consistent formula with the correct surface scaling.

METHODOLOGY:
- Box-counting: cover the structure with boxes of size ε, count N(ε) boxes with
  any filled cell. D_f = -d(log N(ε)) / d(log ε).
- Perimeter: count cells on the structure boundary (filled cells with <8 filled
  Moore neighbors). Perimeter P vs area A gives the surface scaling.
- Self-consistent formula: replace 1/√A with A^((D_f-2)/2) for the surface term.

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
SEEDS = [42, 123, 256, 999]

# Representative (n, decay) combos spanning the unsaturated range
# Reduced from 11 to 6 for tractability
COMBOS = [
    (1000, 0.004),
    (1000, 0.016),
    (2500, 0.002),
    (2500, 0.004),
    (2500, 0.008),
    (5000, 0.002),
]


# --------------------------------------------------------------------------#
# Run simulations and extract structures
# --------------------------------------------------------------------------#

def make_params(n_termites, decay):
    """No boundary (hetero, g=0), with focal bias."""
    p = I14.curvature_params(0.0)
    p["grid_size"] = GRID
    p["n_termites"] = n_termites
    p["material_decay"] = decay
    p["movement_bias"] = 0.3
    p["home_jitter"] = JITTER
    p["jitter_mode"] = "per_step"
    return p


def run_and_extract(n, decay, seed):
    """Run one simulation, return the material field and summary."""
    p = make_params(n, decay)
    r = I14.run_two_region_hetero(p, seed=seed, n_seeds=2, mode="hetero")
    mat = r["_final_material"]
    mat_by_id = r["_final_material_by_id"]
    s = r["summary"]
    return {
        "n": n,
        "decay": decay,
        "seed": seed,
        "fill_pct": round(100.0 * s["final_n_structure_cells"] / (GRID * GRID), 2),
        "cells": s["final_n_structure_cells"],
        "material": mat,
        "material_by_id": mat_by_id,
    }


# --------------------------------------------------------------------------#
# Box-counting fractal dimension
# --------------------------------------------------------------------------#

def box_counting_dimension(binary_array):
    """Compute box-counting fractal dimension.

    binary_array: 2D numpy array, True/1 = filled.
    Returns (D_f, R², box_sizes, box_counts).
    """
    arr = np.asarray(binary_array) > 0
    grid_size = arr.shape[0]

    # Box sizes from 2 to grid_size/2 (powers of 2 for clean scaling)
    box_sizes = []
    box_counts = []
    s = 2
    while s < grid_size // 2:
        # Count boxes of size s×s that contain at least one filled cell
        ny = grid_size // s
        nx = grid_size // s
        count = 0
        for iy in range(ny):
            for ix in range(nx):
                block = arr[iy*s:(iy+1)*s, ix*s:(ix+1)*s]
                if np.any(block):
                    count += 1
        box_sizes.append(s)
        box_counts.append(count)
        s *= 2

    # Also add non-power-of-2 sizes for robustness
    for extra_s in [3, 5, 7, 10, 15, 20, 30, 40]:
        if extra_s >= grid_size // 2:
            continue
        ny = grid_size // extra_s
        nx = grid_size // extra_s
        count = 0
        for iy in range(ny):
            for ix in range(nx):
                block = arr[iy*extra_s:(iy+1)*extra_s, ix*extra_s:(ix+1)*extra_s]
                if np.any(block):
                    count += 1
        if extra_s not in box_sizes:
            box_sizes.append(extra_s)
            box_counts.append(count)

    box_sizes = np.array(box_sizes, dtype=float)
    box_counts = np.array(box_counts, dtype=float)

    # Filter out zero counts
    mask = box_counts > 0
    log_s = np.log(1.0 / box_sizes[mask])
    log_n = np.log(box_counts[mask])

    # Linear fit: log N = -D_f × log(1/ε) + const
    # i.e., log N = D_f × log(1/ε) ... wait, N(ε) ∝ ε^(-D_f)
    # So log N = -D_f × log ε = D_f × log(1/ε)
    A_mat = np.column_stack([log_s, np.ones(len(log_s))])
    coefs, _, _, _ = np.linalg.lstsq(A_mat, log_n, rcond=None)
    d_f = coefs[0]

    # R²
    preds = A_mat @ coefs
    ss_res = np.sum((log_n - preds)**2)
    ss_tot = np.sum((log_n - np.mean(log_n))**2)
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0

    return d_f, r2, box_sizes[mask], box_counts[mask]


# --------------------------------------------------------------------------#
# Perimeter-area scaling
# --------------------------------------------------------------------------#

def perimeter_area(binary_array):
    """Compute perimeter (boundary cells) and area (filled cells).

    Perimeter = filled cells with <8 Moore-neighbor filled cells.
    Returns (area, perimeter).
    """
    arr = np.asarray(binary_array) > 0
    area = int(np.sum(arr))
    if area == 0:
        return 0, 0

    # Count Moore neighbors for each cell via array shifting
    neighbor_count = np.zeros_like(arr, dtype=int)
    for dy in [-1, 0, 1]:
        for dx in [-1, 0, 1]:
            if dy == 0 and dx == 0:
                continue
            shifted = np.roll(np.roll(arr, dy, axis=0), dx, axis=1)
            neighbor_count += shifted.astype(int)

    # Perimeter = filled cells with <8 filled neighbors
    perimeter = int(np.sum(arr & (neighbor_count < 8)))
    return area, perimeter


def perimeter_area_scaling(structures):
    """Fit P ∝ A^gamma across multiple structures.

    structures: list of (area, perimeter) tuples.
    Returns (gamma, R²).
    """
    areas = np.array([s[0] for s in structures], dtype=float)
    perimeters = np.array([s[1] for s in structures], dtype=float)

    # Filter out zeros
    mask = (areas > 10) & (perimeters > 0)
    if np.sum(mask) < 3:
        return 0.0, 0.0, [], []

    log_a = np.log(areas[mask])
    log_p = np.log(perimeters[mask])

    A_mat = np.column_stack([log_a, np.ones(len(log_a))])
    coefs, _, _, _ = np.linalg.lstsq(A_mat, log_p, rcond=None)
    gamma = coefs[0]

    preds = A_mat @ coefs
    ss_res = np.sum((log_p - preds)**2)
    ss_tot = np.sum((log_p - np.mean(log_p))**2)
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0

    return gamma, r2, areas[mask], perimeters[mask]


# --------------------------------------------------------------------------#
# Main
# --------------------------------------------------------------------------#

def main():
    t0 = time.time()
    print("=" * 80)
    print("FRACTAL DIMENSION OF CURVATURE-CHANNEL STRUCTURES — #305")
    print("=" * 80)

    # Step 1: Run simulations and extract structures
    print("\n--- Step 1: Run simulations ---")
    all_results = []
    for n, decay in COMBOS:
        for seed in SEEDS:
            r = run_and_extract(n, decay, seed)
            all_results.append(r)
            print(f"  n={n:>5} decay={decay:.4f} s={seed}: "
                  f"fill={r['fill_pct']:.2f}% cells={r['cells']}")

    # Step 2: Box-counting fractal dimension
    print("\n--- Step 2: Box-counting fractal dimension ---")
    box_results = []
    for r in all_results:
        mat = r["material"]
        binary = (mat > 0).astype(int)
        # Use the combined material for box-counting
        d_f, r2, sizes, counts = box_counting_dimension(binary)
        box_results.append({
            "n": r["n"],
            "decay": r["decay"],
            "seed": r["seed"],
            "fill_pct": r["fill_pct"],
            "cells": r["cells"],
            "d_f": round(d_f, 4),
            "r2": round(r2, 4),
        })
        print(f"  n={r['n']:>5} decay={r['decay']:.4f} s={r['seed']}: "
              f"D_f={d_f:.3f} R²={r2:.3f} fill={r['fill_pct']:.1f}%")

    # Aggregate by (n, decay)
    print("\n--- Box-counting D_f by (n, decay) ---")
    by_combo = {}
    for br in box_results:
        key = (br["n"], br["decay"])
        by_combo.setdefault(key, []).append(br)
    for (n, decay), group in sorted(by_combo.items()):
        dfs = [g["d_f"] for g in group]
        mean_df = np.mean(dfs)
        std_df = np.std(dfs)
        print(f"  n={n:>5} decay={decay:.4f}: D_f={mean_df:.3f} ± {std_df:.3f}")

    # Step 3: Perimeter-area scaling
    print("\n--- Step 3: Perimeter-area scaling ---")
    pa_data = []
    for r in all_results:
        mat = r["material"]
        binary = (mat > 0).astype(int)
        area, perim = perimeter_area(binary)
        if area > 10 and perim > 0:
            pa_data.append((area, perim))

    gamma, r2_pa, areas, perimeters = perimeter_area_scaling(pa_data)
    print(f"  P ∝ A^gamma: gamma = {gamma:.4f}, R² = {r2_pa:.4f}")
    print(f"  (For a disk: gamma = 0.5; for DLA: gamma ≈ 1.0)")
    print(f"  Surface fraction ∝ A^(gamma-1) = A^({gamma-1:.4f})")
    print(f"  (For a disk: A^(-0.5); the old formula used A^(-0.5))")

    # Also compute P/A for each structure and report
    print(f"\n  Per-area data ({len(pa_data)} structures):")
    print(f"  {'area':>8}  {'perim':>8}  {'P/A':>8}")
    for a, p in sorted(pa_data):
        print(f"  {a:>8}  {p:>8}  {p/a:>8.4f}")

    # Step 4: Re-fit self-consistent formula with correct surface scaling
    print("\n--- Step 4: Re-fit self-consistent formula ---")
    # Load the fill equilibrium data
    fe_path = os.path.join(SIM14_DIR, "output", "fill_equilibrium.json")
    with open(fe_path) as f:
        fe = json.load(f)
    data_points = [(d["n"], d["decay"], d["fill_pct"]) for d in fe["data_points"]]
    unsaturated = [(n, dec, fill) for n, dec, fill in data_points if fill < 95.0]

    print(f"  Data points: {len(unsaturated)}")
    print(f"  Surface scaling exponent (gamma-1): {gamma-1:.4f}")

    # Self-consistent with fractal scaling
    def predict_fill_fractal(n, decay, K, surf_exp=gamma - 1):
        fill_frac = 0.1
        for _ in range(200):
            total_mat = fill_frac * GRID * GRID
            surface_frac = max(total_mat, 1.0) ** surf_exp
            p_dep = 0.01 + K * surface_frac
            p_dep = min(p_dep, 1.0)
            L = 0.3 / (p_dep + 0.3)
            new_fill = n * L * p_dep * 1.0 / (decay * GRID * GRID)
            new_fill = min(new_fill, 0.999)
            if abs(new_fill - fill_frac) < 1e-8:
                break
            fill_frac = new_fill
        return fill_frac * 100.0

    # Grid search over K
    best_K = None
    best_ss = np.inf
    for K in np.linspace(0.001, 50.0, 5000):
        ss = sum((predict_fill_fractal(n, dec, K) - fill)**2
                 for n, dec, fill in unsaturated)
        if ss < best_ss:
            best_ss = ss
            best_K = K

    # Refine
    lo = max(best_K - 2.0, 0.001)
    hi = best_K + 2.0
    for _ in range(200):
        mid = (lo + hi) / 2
        ss_mid = sum((predict_fill_fractal(n, dec, mid) - fill)**2
                     for n, dec, fill in unsaturated)
        ss_mid_lo = sum((predict_fill_fractal(n, dec, (mid + lo) / 2) - fill)**2
                        for n, dec, fill in unsaturated)
        if ss_mid_lo < ss_mid:
            hi = mid
        else:
            lo = mid
    best_K = (lo + hi) / 2
    best_ss = sum((predict_fill_fractal(n, dec, best_K) - fill)**2
                  for n, dec, fill in unsaturated)

    ss_tot = sum((fill - np.mean([f for _, _, f in unsaturated]))**2
                 for _, _, fill in unsaturated)
    r2_sc = 1.0 - best_ss / ss_tot

    print(f"  Fractal self-consistent: K={best_K:.4f}, R²={r2_sc:.4f}")
    print(f"  (Old 1/√A formula: R²={fe.get('self_consistent_fit', {}).get('r2', 'N/A')})")
    print(f"  (Empirical power law: R²={fe['power_law_fit']['r2']:.4f})")

    # Predictions
    print(f"\n  {'n':>6}  {'decay':>8}  {'actual':>8}  {'pred':>8}  {'err':>6}")
    sc_preds = []
    for n, dec, fill in sorted(unsaturated, key=lambda x: (x[1], x[0])):
        pred = predict_fill_fractal(n, dec, best_K)
        err = pred - fill
        sc_preds.append({"n": n, "decay": dec, "actual": fill,
                         "predicted": round(pred, 2), "error": round(err, 2)})
        print(f"  {n:>6}  {dec:>8.4f}  {fill:>8.2f}  {pred:>8.2f}  {err:>6.2f}")

    # Step 5: Determinism check
    print("\n--- Step 5: Determinism check ---")
    r1 = run_and_extract(2500, 0.002, 42)
    r2 = run_and_extract(2500, 0.002, 42)
    det_ok = r1["cells"] == r2["cells"]
    print(f"  Run 1: cells={r1['cells']}")
    print(f"  Run 2: cells={r2['cells']}")
    print(f"  Deterministic: {det_ok}")

    # Self-test: box-counting on known fractals
    print("\n--- Self-test: box-counting on known patterns ---")
    # Solid square: D_f should be ~2.0
    solid = np.ones((80, 80))
    d_solid, r2_solid, _, _ = box_counting_dimension(solid)
    print(f"  Solid 80×80: D_f={d_solid:.3f} (expect ~2.0) R²={r2_solid:.3f}")

    # Sierpinski carpet-like: D_f should be ~1.89
    carpet = np.ones((81, 81))
    for i in range(81):
        for j in range(81):
            if (i % 3 == 1) and (j % 3 == 1):
                # Remove center of each 3x3 block recursively
                i3, j3 = i, j
                while i3 > 0 and j3 > 0:
                    if i3 % 3 == 1 and j3 % 3 == 1:
                        carpet[i, j] = 0
                        break
                    i3 //= 3
                    j3 //= 3
    d_carpet, r2_carpet, _, _ = box_counting_dimension(carpet)
    print(f"  Sierpinski carpet: D_f={d_carpet:.3f} (expect ~1.89) R²={r2_carpet:.3f}")

    # Line: D_f should be ~1.0
    line_arr = np.zeros((80, 80))
    line_arr[40, :] = 1
    d_line, r2_line, _, _ = box_counting_dimension(line_arr)
    print(f"  Horizontal line: D_f={d_line:.3f} (expect ~1.0) R²={r2_line:.3f}")

    # Step 6: Save results
    print("\n--- Step 6: Save results ---")
    elapsed = time.time() - t0
    output = {
        "description": "Fractal dimension of curvature-channel structures — #305",
        "date": "2026-11-28",
        "grid": GRID,
        "combos": [{"n": n, "decay": decay} for n, decay in COMBOS],
        "seeds": SEEDS,
        "box_counting": box_results,
        "box_counting_by_combo": {
            f"n{n}_decay{decay}": {
                "n": n,
                "decay": decay,
                "mean_df": round(np.mean([g["d_f"] for g in group]), 4),
                "std_df": round(np.std([g["d_f"] for g in group]), 4),
                "mean_r2": round(np.mean([g["r2"] for g in group]), 4),
            }
            for (n, decay), group in sorted(by_combo.items())
        },
        "perimeter_area": {
            "gamma": round(gamma, 4),
            "r2": round(r2_pa, 4),
            "surface_exponent": round(gamma - 1, 4),
            "n_structures": len(pa_data),
            "areas": [int(a) for a in areas],
            "perimeters": [int(p) for p in perimeters],
        },
        "self_consistent_fractal": {
            "K": round(best_K, 6),
            "r2": round(r2_sc, 4),
            "surface_exponent": round(gamma - 1, 4),
            "predictions": sc_preds,
        },
        "comparison": {
            "power_law_r2": fe["power_law_fit"]["r2"],
            "self_consistent_disk_r2": fe.get("self_consistent_fit", {}).get("r2", -0.27),
            "self_consistent_fractal_r2": round(r2_sc, 4),
        },
        "selftest": {
            "solid_square_df": round(d_solid, 4),
            "sierpinski_carpet_df": round(d_carpet, 4),
            "line_df": round(d_line, 4),
        },
        "determinism": {
            "run1_cells": r1["cells"],
            "run2_cells": r2["cells"],
            "deterministic": det_ok,
        },
        "elapsed_seconds": round(elapsed, 1),
    }

    out_path = os.path.join(SIM14_DIR, "output", "fractal_dimension.json")
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)
    print(f"  Saved to {out_path}")
    print(f"  Elapsed: {elapsed:.1f}s")

    return output, elapsed


if __name__ == "__main__":
    main()
