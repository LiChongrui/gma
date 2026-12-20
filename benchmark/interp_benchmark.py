#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Benchmark GMA interpolation methods with available external counterparts.

Runs in the local Anaconda base environment. No packages are installed by this script.
"""

from __future__ import annotations

import argparse
import csv
import ctypes
import importlib
import math
import os
import statistics
import sys
import time
import traceback
from pathlib import Path

# The bundled GDAL runtime needs the matching OpenSSL DLLs to be loaded first.
_anaconda_lib = r"C:\Users\suppe\anaconda3\Library\bin"
ctypes.WinDLL(os.path.join(_anaconda_lib, "libcrypto-3-x64.dll"))
ctypes.WinDLL(os.path.join(_anaconda_lib, "libssl-3-x64.dll"))

import numpy as np
import gma
from gma.smc import interp as gma_interp

from scipy.spatial import cKDTree
from scipy.interpolate import RBFInterpolator, bisplrep, bisplev
from numpy.polynomial.polynomial import polyvander2d

try:
    from metpy.interpolate import interpolate_to_points, natural_neighbor_to_points
    METPY_OK = True
except Exception:
    METPY_OK = False

try:
    from pykrige.ok import OrdinaryKriging
    PYKRIGE_OK = True
except Exception:
    PYKRIGE_OK = False


OUT_DIR = Path(r"D:\github\gma\benchmark")
CSV_PATH = OUT_DIR / "interp_benchmark_results.csv"
MD_PATH = OUT_DIR / "interp_benchmark_report.md"
GRID_PATH = OUT_DIR / "interp_benchmark_grids.npz"

CRS = 3857
XMIN, YMIN, XMAX, YMAX = 0.0, 0.0, 10000.0, 10000.0
BOUNDS = (XMIN, YMIN, XMAX, YMAX)
SEARCH_RADIUS = 1200.0
K_NEIGHBORS = 12
POWER = 2.0
WARMUP = 1
REPEATS = 3

SCENARIOS = {
    "small": {"n_points": 200, "grid": 64},
    "medium": {"n_points": 400, "grid": 96},
}

GMA_METHODS = [
    name
    for name in [
        "nearest",
        "idw",
        "rbf",
        "b_spline",
        "trend",
        "kriging",
        "natural_neighbor",
        "anusplin",
    ]
    if hasattr(gma_interp, name)
]


def truth(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Smooth analytic field used as the reference surface."""
    L = XMAX - XMIN
    return (
        15.0
        + 5.0 * np.sin(2.0 * np.pi * x / L) * np.cos(2.0 * np.pi * y / L)
        + 2.0 * np.sin(2.0 * np.pi * (x + y) / L)
        + 8.0e-4 * x
        + 4.0e-4 * y
    )


def finite_array(a) -> np.ndarray:
    arr = np.ma.filled(np.asarray(a), np.nan) if np.ma.isMaskedArray(a) else np.asarray(a)
    return np.asarray(arr, dtype=float)


def metrics(pred: np.ndarray, ref: np.ndarray) -> dict:
    p = finite_array(pred)
    if p.shape != ref.shape:
        return {"rmse": np.nan, "mae": np.nan, "maxae": np.nan, "valid_ratio": 0.0}
    mask = np.isfinite(p) & np.isfinite(ref)
    if not np.any(mask):
        return {"rmse": np.nan, "mae": np.nan, "maxae": np.nan, "valid_ratio": 0.0}
    err = p[mask] - ref[mask]
    return {
        "rmse": float(np.sqrt(np.mean(err**2))),
        "mae": float(np.mean(np.abs(err))),
        "maxae": float(np.max(np.abs(err))),
        "valid_ratio": float(mask.size / ref.size),
    }


def timed(fn, repeats: int = REPEATS, warmup: int = WARMUP):
    for _ in range(warmup):
        fn()
    times = []
    result = None
    for _ in range(repeats):
        t0 = time.perf_counter()
        result = fn()
        times.append((time.perf_counter() - t0) * 1000.0)
    return result, times


def geo_centers(gt, shape) -> tuple[np.ndarray, np.ndarray]:
    x0, dx, _, y0, _, dy = tuple(float(v) for v in gt[:6])
    xs = x0 + dx * (np.arange(shape[1], dtype=float) + 0.5)
    ys = y0 + dy * (np.arange(shape[0], dtype=float) + 0.5)
    return np.meshgrid(xs, ys)


def apply_gma(name, points, values, resolution):
    kw = {
        "nearest": {},
        "idw": {"power": POWER, "search_radius": K_NEIGHBORS},
        "rbf": {"kernel": "thin_plate_spline", "search_radius": K_NEIGHBORS},
        "b_spline": {"weights": 0.1},
        "trend": {"order": 1},
        "kriging": {
            "variogram_model": "Linear",
            "search_radius": K_NEIGHBORS,
            "method": "Ordinary",
        },
        "natural_neighbor": {},
        "anusplin": {"order": 2, "coord_scale": "auto"},
    }[name]

    fn = getattr(gma_interp, name)
    try:
        res = fn(
            points,
            values,
            bounds=BOUNDS,
            resolution=resolution,
            crs=CRS,
            **kw,
        )
    except TypeError:
        if name == "natural_neighbor":
            res = fn(points, values, resolution=resolution, crs=CRS, **kw)
        else:
            raise

    data = finite_array(getattr(res, "data", res))
    gt = getattr(res, "geo_transform", None)
    if gt is None:
        gt = getattr(res, "geotransform", None)
    return data, gt


def run_gma(name, points, values, resolution):
    result, times = timed(lambda: apply_gma(name, points, values, resolution))
    data, gt = result
    if gt is None:
        raise RuntimeError("No geo_transform returned by GMA")
    X, Y = geo_centers(gt, data.shape)
    return data, X, Y, times


def scipy_nearest(points, values, X, Y):
    xi = np.c_[X.ravel(), Y.ravel()]
    idx = cKDTree(points).query(xi)[1]
    return values[idx].reshape(X.shape)


def scipy_idw(points, values, X, Y):
    xi = np.c_[X.ravel(), Y.ravel()]
    dist, idx = cKDTree(points).query(xi, k=K_NEIGHBORS)
    w = np.where(dist <= 0, 1.0e-12, dist) ** (-POWER)
    return (np.sum(w * values[idx], axis=1) / np.sum(w, axis=1)).reshape(X.shape)


def scipy_rbf(points, values, X, Y):
    xi = np.c_[X.ravel(), Y.ravel()]
    model = RBFInterpolator(
        points,
        values,
        kernel="thin_plate_spline",
        neighbors=K_NEIGHBORS,
        smoothing=0.0,
    )
    return model(xi).reshape(X.shape)


def scipy_bspline(points, values, X, Y):
    tck = bisplrep(
        points[:, 0],
        points[:, 1],
        values,
        w=np.full(len(values), 0.1),
    )
    xv = X[0, :]
    yv = Y[:, 0]
    order = np.argsort(yv)
    out_sorted = np.asarray(bisplev(xv, yv[order], tck))
    out = np.empty_like(out_sorted)
    out[order, :] = out_sorted
    return out


def numpy_trend(points, values, X, Y):
    A = polyvander2d(points[:, 0], points[:, 1], [1, 1])
    coef = np.linalg.lstsq(A, values, rcond=None)[0]
    B = polyvander2d(X.ravel(), Y.ravel(), [1, 1])
    return (B @ coef).reshape(X.shape)


def pykrige_ok(points, values, X, Y):
    ok = OrdinaryKriging(
        points[:, 0],
        points[:, 1],
        values,
        variogram_model="linear",
    )
    z, _ = ok.execute("points", X.ravel(), Y.ravel())
    return np.asarray(z).reshape(X.shape)


def metpy_point(name, points, values, X, Y):
    xi = np.c_[X.ravel(), Y.ravel()]
    if name == "metpy_nearest":
        out = interpolate_to_points(points, values, xi, interp_type="nearest")
    elif name == "metpy_natural":
        out = natural_neighbor_to_points(points, values, xi)
    else:
        raise ValueError(name)
    return np.asarray(out).reshape(X.shape)


def make_row(scenario, method, library, equivalence, values, X, Y, times, extra=None):
    ref = truth(X, Y)
    m = metrics(values, ref)
    return {
        "scenario": scenario,
        "method": method,
        "library": library,
        "equivalence": equivalence,
        "status": "ok",
        "n_points": int(extra["n_points"]) if extra else "",
        "grid": int(extra["grid"]) if extra else "",
        "repeats": len(times),
        "median_ms": statistics.median(times),
        "mean_ms": statistics.fmean(times),
        "min_ms": min(times),
        "max_ms": max(times),
        "rmse": m["rmse"],
        "mae": m["mae"],
        "maxae": m["maxae"],
        "valid_ratio": m["valid_ratio"],
        "shape": f"{values.shape[0]}x{values.shape[1]}",
        "error": "",
    }


def error_row(scenario, method, library, equivalence, exc, extra=None, status="error"):
    return {
        "scenario": scenario,
        "method": method,
        "library": library,
        "equivalence": equivalence,
        "status": status,
        "n_points": int(extra["n_points"]) if extra else "",
        "grid": int(extra["grid"]) if extra else "",
        "repeats": 0,
        "median_ms": np.nan,
        "mean_ms": np.nan,
        "min_ms": np.nan,
        "max_ms": np.nan,
        "rmse": np.nan,
        "mae": np.nan,
        "maxae": np.nan,
        "valid_ratio": np.nan,
        "shape": "",
        "error": f"{type(exc).__name__}: {exc}"[:300],
    }


def fmt(v, digits=3):
    if isinstance(v, str):
        return v if v else "-"
    try:
        if v is None or not math.isfinite(v):
            return "n/a"
    except TypeError:
        pass
    if isinstance(v, float):
        return f"{v:.{digits}f}"
    return str(v)


def write_report(rows, env):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with CSV_PATH.open("w", newline="", encoding="utf-8-sig") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    lines = []
    lines.append("# Interpolation benchmark: GMA and external counterparts")
    lines.append("")
    lines.append("## Environment")
    lines.append("")
    lines.append("| Item | Value |")
    lines.append("|---|---|")
    for k, v in env.items():
        lines.append(f"| {k} | {v} |")
    lines.append("")
    lines.append(
        "GMA methods are the benchmark baseline. Each external row is the single closest "
        "same-rule implementation (MetPy / SciPy / PyKrige / NumPy) for one GMA method; "
        "methods with no valid external counterpart are benchmarked inside GMA only."
    )
    lines.append("")

    for scenario in SCENARIOS:
        srows = [r for r in rows if r["scenario"] == scenario]
        lines.append(f"## Scenario: {scenario}")
        lines.append("")
        lines.append(
            f"- Points: {SCENARIOS[scenario]['n_points']}; "
            f"target grid: {SCENARIOS[scenario]['grid']} x {SCENARIOS[scenario]['grid']}"
        )
        lines.append("- Warm-up: 1 run; timed repeats: 3; statistic: median wall time")
        lines.append("- Error reference: smooth analytic field at GMA grid-cell centers")
        lines.append("")

        lines.append("### GMA internal performance")
        lines.append("")
        lines.append("| GMA method | Median (ms) | Mean (ms) | RMSE | MAE | Valid ratio | Status |")
        lines.append("|---|---:|---:|---:|---:|---:|---|")
        gma_rows = [r for r in srows if r["library"] == "gma"]
        gma_rows.sort(key=lambda r: (r["status"] != "ok", r["median_ms"]))
        for r in gma_rows:
            lines.append(
                f"| {r['method']} | {fmt(r['median_ms'], 2)} | {fmt(r['mean_ms'], 2)} | "
                f"{fmt(r['rmse'])} | {fmt(r['mae'])} | {fmt(r['valid_ratio'], 3)} | {r['status']} |"
            )
        lines.append("")

        lines.append("### External comparison")
        lines.append("")
        lines.append("| GMA method | External method | Equivalence | Median GMA (ms) | Median ext. (ms) | Speed ratio ext./GMA | RMSE GMA | RMSE ext. | Status |")
        lines.append("|---|---|---|---:|---:|---:|---:|---:|---|")
        ext_rows = [r for r in srows if r["library"] != "gma"]
        ext_rows.sort(key=lambda r: (r["method"], r["library"]))
        for r in ext_rows:
            g = next((x for x in gma_rows if x["method"] == r["method"]), None)
            if g and g["status"] == "ok" and r["status"] == "ok" and r["median_ms"] > 0:
                ratio = r["median_ms"] / g["median_ms"]
                ratio_s = fmt(ratio, 2)
                gmed = fmt(g["median_ms"], 2)
                grmse = fmt(g["rmse"])
            else:
                ratio_s = "n/a"
                gmed = fmt(g["median_ms"], 2) if g else "-"
                grmse = fmt(g["rmse"]) if g else "-"
            lines.append(
                f"| {r['method']} | {r['library']} | {r['equivalence']} | {gmed} | "
                f"{fmt(r['median_ms'], 2)} | {ratio_s} | {grmse} | {fmt(r['rmse'])} | {r['status']} |"
            )
        lines.append("")

        ok = [r for r in gma_rows if r["status"] == "ok"]
        if ok:
            fastest = min(ok, key=lambda r: r["median_ms"])
            slowest = max(ok, key=lambda r: r["median_ms"])
            best = min(
                [r for r in ok if math.isfinite(r["rmse"])],
                key=lambda r: r["rmse"],
                default=None,
            )
            lines.append(
                f"Summary: fastest GMA method is `{fastest['method']}` "
                f"({fmt(fastest['median_ms'], 2)} ms); slowest is `{slowest['method']}` "
                f"({fmt(slowest['median_ms'], 2)} ms)."
            )
            if best:
                lines.append(
                    f" Lowest RMSE among GMA methods is `{best['method']}` ({fmt(best['rmse'])})."
                )
            lines.append("")

    lines.append("## Notes")
    lines.append("")
    lines.append("- `gma` results include grid construction and are timed through the public API.")
    lines.append("- External methods are timed on the exact cell centers returned by the paired GMA method.")
    lines.append("- One closest same-rule external counterpart per GMA method; non-equivalent implementations are omitted.")
    lines.append("- SciPy kNN-IDW and SciPy local thin-plate RBF are same-rule helpers, not separate products.")
    lines.append("- The benchmark was executed with the local Anaconda base Python environment.")
    lines.append("- ANUSPLIN is benchmarked only when the installed gma exposes `gma.smc.interp.anusplin`.")
    lines.append("- Kriging is compared with PyKrige only when PyKrige is importable in the selected environment.")
    lines.append("- Errors marked `n/a` indicate the method failed or returned no finite values.")
    lines.append("")

    MD_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {CSV_PATH}")
    print(f"Wrote {MD_PATH}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenario", choices=["small", "medium", "all"], default="all")
    args = parser.parse_args()

    env = {
        "Python": sys.version.split()[0],
        "Environment": sys.executable,
        "gma": getattr(gma, "__version__", "unknown"),
        "NumPy": np.__version__,
        "SciPy": importlib.import_module("scipy").__version__,
        "pandas": importlib.import_module("pandas").__version__,
        "MetPy": importlib.import_module("metpy").__version__ if METPY_OK else "not installed",
        "PyKrige": importlib.import_module("pykrige").__version__ if PYKRIGE_OK else "not installed",
        "CRS": f"EPSG:{CRS}",
        "Reference field": "sin/cos surface with linear trend",
    }

    scenarios = list(SCENARIOS) if args.scenario == "all" else [args.scenario]
    rows = []
    grid_arrays = {}

    for scenario in scenarios:
        cfg = SCENARIOS[scenario]
        n = cfg["n_points"]
        grid = cfg["grid"]
        rng = np.random.default_rng(20261215 + n)
        points = rng.uniform(100.0, 9900.0, size=(n, 2))
        values = truth(points[:, 0], points[:, 1])
        resolution = (XMAX - XMIN) / grid
        extra = {"n_points": n, "grid": grid}

        # Reference field and sample points for spatial-result figures.
        gx = XMIN + (np.arange(grid, dtype=float) + 0.5) * resolution
        gy = YMIN + (np.arange(grid, dtype=float) + 0.5) * resolution
        GX, GY = np.meshgrid(gx, gy)
        grid_arrays[f"{scenario}__truth"] = truth(GX, GY).astype(np.float32)
        grid_arrays[f"{scenario}__points"] = points.astype(np.float32)
        grid_arrays[f"{scenario}__bounds"] = np.array([XMIN, YMIN, XMAX, YMAX], dtype=np.float64)

        gma_outputs = {}
        for name in GMA_METHODS:
            print(f"[{scenario}] GMA {name} ...", flush=True)
            try:
                data, X, Y, times = run_gma(name, points, values, resolution)
                gma_outputs[name] = (data, X, Y)
                grid_arrays[f"{scenario}__{name}"] = data.astype(np.float32)
                grid_arrays[f"{scenario}__ref__{name}"] = truth(X, Y).astype(np.float32)
                rows.append(make_row(scenario, name, "gma", "reference", data, X, Y, times, extra))
            except Exception as exc:
                rows.append(error_row(scenario, name, "gma", "reference", exc, extra))
                traceback.print_exc()

        pairs = []
        # One closest same-rule external counterpart per GMA method.
        if METPY_OK:
            pairs.append(("nearest", "metpy_nearest", "MetPy nearest", "exact"))
        else:
            pairs.append(("nearest", "scipy_nearest", "SciPy cKDTree nearest", "exact"))
        pairs.extend([
            ("idw", "scipy_idw", "SciPy kNN-IDW", "same-rule helper"),
            ("rbf", "scipy_rbf", "SciPy local thin-plate RBF", "same-rule helper"),
            ("b_spline", "scipy_bspline", "SciPy bisplrep/bisplev", "closest equivalent"),
            ("trend", "numpy_trend", "NumPy polyvander2d + lstsq", "closest equivalent"),
        ])
        if METPY_OK:
            pairs.append(("natural_neighbor", "metpy_natural", "MetPy natural neighbor", "exact algorithm family"))
        if PYKRIGE_OK:
            pairs.append(("kriging", "pykrige_ok", "PyKrige OrdinaryKriging", "closest equivalent"))
        else:
            rows.append(error_row(
                scenario,
                "kriging",
                "PyKrige OrdinaryKriging",
                "not available",
                RuntimeError("PyKrige not installed in selected environment"),
                extra,
                status="skipped",
            ))

        dispatch = {
            "scipy_nearest": scipy_nearest,
            "scipy_idw": scipy_idw,
            "scipy_rbf": scipy_rbf,
            "scipy_bspline": scipy_bspline,
            "numpy_trend": numpy_trend,
            "pykrige_ok": pykrige_ok if PYKRIGE_OK else None,
        }
        if METPY_OK:
            for key in ["metpy_nearest", "metpy_natural"]:
                dispatch[key] = lambda p, v, X, Y, k=key: metpy_point(k, p, v, X, Y)

        for gname, key, label, equivalence in pairs:
            print(f"[{scenario}] external {label} ...", flush=True)
            if gname not in gma_outputs:
                continue
            fn = dispatch.get(key)
            if fn is None:
                rows.append(error_row(scenario, gname, label, equivalence, RuntimeError("dependency unavailable"), extra))
                continue
            _, X, Y = gma_outputs[gname]
            try:
                out, times = timed(lambda: fn(points, values, X, Y))
                rows.append(make_row(scenario, gname, label, equivalence, out, X, Y, times, extra))
            except Exception as exc:
                rows.append(error_row(scenario, gname, label, equivalence, exc, extra))
                traceback.print_exc()

    write_report(rows, env)
    np.savez_compressed(GRID_PATH, **grid_arrays)
    print(f"Wrote {GRID_PATH}")


if __name__ == "__main__":
    main()
