#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Build a self-contained HTML report from interp_benchmark_results.csv."""

from __future__ import annotations

import base64
import csv
import html
import io
import math
from pathlib import Path

import numpy as np
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "interp_benchmark_results.csv"
GRID_PATH = BASE_DIR / "interp_benchmark_grids.npz"
HTML_PATH = BASE_DIR / "interp_benchmark_report.html"

COLORS = {
    "small": "#2563eb",
    "medium": "#0d9488",
    "ink": "#17212b",
    "muted": "#64707c",
    "grid": "#e8e5dd",
    "axis": "#6b7785",
    "accent": "#b42318",
}

# One closest same-rule external counterpart per GMA method.
PAIR_ORDER = [
    ("nearest", "MetPy nearest", "nearest · MetPy nearest"),
    ("idw", "SciPy kNN-IDW", "idw · SciPy kNN-IDW"),
    ("rbf", "SciPy local thin-plate RBF", "rbf · SciPy local RBF"),
    ("b_spline", "SciPy bisplrep/bisplev", "b_spline · SciPy bisplrep"),
    ("trend", "NumPy polyvander2d + lstsq", "trend · NumPy lstsq"),
    ("kriging", "PyKrige OrdinaryKriging", "kriging · PyKrige OK"),
    ("natural_neighbor", "MetPy natural neighbor", "natural_neighbor · MetPy NN"),
]

GMA_ORDER = [
    "nearest",
    "idw",
    "rbf",
    "b_spline",
    "trend",
    "kriging",
    "natural_neighbor",
    "anusplin",
]

LABEL_POS = {
    "small": {
        "b_spline": (8, 4, "start"),
        "trend": (8, -4, "start"),
        "nearest": (8, 4, "start"),
        "idw": (8, -6, "start"),
        "kriging": (8, 4, "start"),
        "rbf": (-8, -8, "end"),
        "anusplin": (8, -8, "start"),
        "natural_neighbor": (-8, -8, "end"),
    },
    "medium": {
        "trend": (8, -4, "start"),
        "b_spline": (8, 4, "start"),
        "nearest": (8, 4, "start"),
        "idw": (8, -6, "start"),
        "kriging": (8, -6, "start"),
        "rbf": (-8, 16, "end"),
        "anusplin": (8, -10, "start"),
        "natural_neighbor": (-8, -8, "end"),
    },
}

EQUIV = {
    "reference": ("GMA 内部", "internal"),
    "exact": ("直接对应", "exact"),
    "same-rule helper": ("同规则辅助", "same"),
    "closest equivalent": ("最接近等价", "closest"),
    "global RBF": ("全局 RBF", "global"),
    "not equivalent": ("不等价", "not"),
    "exact algorithm family": ("同算法族", "family"),
}

ENV = [
    ("Python", "3.12.3"),
    ("gma", "3.0.3"),
    ("NumPy", "2.4.6"),
    ("SciPy", "1.18.0"),
    ("pandas", "2.3.3"),
    ("MetPy", "1.7.1"),
    ("PyKrige", "1.7.3"),
    ("CRS", "EPSG:3857"),
]


def esc(value) -> str:
    return html.escape(str(value))


def fmt_num(value: float, digits: int = 2) -> str:
    return f"{value:,.{digits}f}"


def fmt_chart_ms(value: float) -> str:
    if value >= 1000:
        return f"{value:,.0f}"
    if value >= 100:
        return f"{value:,.1f}"
    return f"{value:.2f}"


def fmt_ratio(value: float) -> str:
    return f"{value:.2f}×"


def badge(equivalence: str) -> str:
    label, cls = EQUIV.get(equivalence, (equivalence, "not"))
    return f'<span class="badge {cls}">{esc(label)}</span>'


def read_data():
    with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    for row in rows:
        for key in ("n_points", "grid", "repeats"):
            row[key] = int(row[key])
        for key in ("median_ms", "mean_ms", "min_ms", "max_ms", "rmse", "mae", "maxae", "valid_ratio"):
            row[key] = float(row[key])
    gma = {"small": {}, "medium": {}}
    external = {"small": {}, "medium": {}}
    for row in rows:
        scenario = row["scenario"]
        if row["library"] == "gma":
            gma[scenario][row["method"]] = row
        else:
            external[scenario][(row["method"], row["library"])] = row
    assert len(rows) == 30, len(rows)
    assert all(row["status"] == "ok" for row in rows)
    for scenario in ("small", "medium"):
        assert set(gma[scenario]) == set(GMA_ORDER), (scenario, sorted(gma[scenario]))
        assert len(external[scenario]) == len(PAIR_ORDER), (scenario, len(external[scenario]))
    return rows, gma, external


def chart_runtime(gma) -> str:
    width, height = 980, 440
    left, right, top, bottom = 174, 108, 38, 52
    methods = sorted(gma["small"], key=lambda m: gma["small"][m]["median_ms"])
    plot_w = width - left - right
    plot_h = height - top - bottom
    lo, hi = 0.1, 100000.0
    log_lo, log_hi = math.log10(lo), math.log10(hi)

    def sx(value: float) -> float:
        return left + (math.log10(value) - log_lo) / (log_hi - log_lo) * plot_w

    row_h = plot_h / len(methods)
    bar_h = 13.0
    gap = 5.0
    parts = [
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="GMA 运行时间横比">',
        '<rect x="0" y="0" width="980" height="440" fill="#ffffff"/>',
    ]
    for tick in (0.1, 1, 10, 100, 1000, 10000, 100000):
        x = sx(tick)
        parts.append(f'<line x1="{x:.1f}" y1="{top - 8}" x2="{x:.1f}" y2="{height - bottom}" class="grid-line"/>')
        label = {0.1: "0.1", 1: "1", 10: "10", 100: "100", 1000: "1k", 10000: "10k", 100000: "100k"}[tick]
        parts.append(f'<text x="{x:.1f}" y="{height - bottom + 20}" class="axis-text" text-anchor="middle">{label}</text>')
    parts.append(
        f'<text x="{left + plot_w / 2:.1f}" y="{height - 10}" class="axis-title" text-anchor="middle">中位耗时 (ms，对数刻度)</text>'
    )

    for idx, method in enumerate(methods):
        center = top + idx * row_h + row_h / 2
        parts.append(
            f'<text x="{left - 12}" y="{center + 4:.1f}" class="method-label" text-anchor="end">{esc(method)}</text>'
        )
        for scenario, color, dy in (
            ("small", COLORS["small"], -bar_h - gap / 2),
            ("medium", COLORS["medium"], gap / 2),
        ):
            value = gma[scenario][method]["median_ms"]
            x1 = sx(value)
            y = center + dy
            parts.append(
                f'<rect x="{left}" y="{y:.1f}" width="{max(x1 - left, 1.2):.1f}" height="{bar_h}" rx="3" fill="{color}" opacity="0.93">'
                f'<title>{esc(method)} · {scenario}: {fmt_num(value)} ms</title></rect>'
            )
            parts.append(
                f'<text x="{x1 + 6:.1f}" y="{y + bar_h - 2:.1f}" class="value-label">{fmt_chart_ms(value)}</text>'
            )
    parts.append("</svg>")
    return "".join(parts)


def chart_rmse(gma) -> str:
    width, height = 980, 430
    left, right, top, bottom = 176, 86, 38, 52
    methods = sorted(gma["small"], key=lambda m: gma["small"][m]["rmse"])
    plot_w = width - left - right
    plot_h = height - top - bottom
    xmax = 4.0

    def sx(value: float) -> float:
        return left + value / xmax * plot_w

    row_h = plot_h / len(methods)
    bar_h = 13.0
    gap = 5.0
    parts = [
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="GMA RMSE 对比">',
        '<rect x="0" y="0" width="980" height="430" fill="#ffffff"/>',
    ]
    for tick in (0, 1, 2, 3, 4):
        x = sx(tick)
        parts.append(f'<line x1="{x:.1f}" y1="{top - 8}" x2="{x:.1f}" y2="{height - bottom}" class="grid-line"/>')
        parts.append(f'<text x="{x:.1f}" y="{height - bottom + 20}" class="axis-text" text-anchor="middle">{tick}</text>')
    parts.append(
        f'<text x="{left + plot_w / 2:.1f}" y="{height - 10}" class="axis-title" text-anchor="middle">RMSE（越低越好）</text>'
    )
    for idx, method in enumerate(methods):
        center = top + idx * row_h + row_h / 2
        parts.append(
            f'<text x="{left - 12}" y="{center + 4:.1f}" class="method-label" text-anchor="end">{esc(method)}</text>'
        )
        for scenario, color, dy in (
            ("small", COLORS["small"], -bar_h - gap / 2),
            ("medium", COLORS["medium"], gap / 2),
        ):
            value = gma[scenario][method]["rmse"]
            x1 = sx(value)
            y = center + dy
            parts.append(
                f'<rect x="{left}" y="{y:.1f}" width="{max(x1 - left, 1.2):.1f}" height="{bar_h}" rx="3" fill="{color}" opacity="0.93">'
                f'<title>{esc(method)} · {scenario}: RMSE {value:.4f}</title></rect>'
            )
            parts.append(
                f'<text x="{x1 + 6:.1f}" y="{y + bar_h - 2:.1f}" class="value-label">{value:.3f}</text>'
            )
    parts.append("</svg>")
    return "".join(parts)


def chart_external_ratio(gma, external) -> str:
    width, height = 980, 440
    left, right, top, bottom = 286, 74, 38, 54
    plot_w = width - left - right
    plot_h = height - top - bottom
    rows = []
    for method, library, short_label in PAIR_ORDER:
        small = external["small"][(method, library)]
        medium = external["medium"][(method, library)]
        rs = small["median_ms"] / gma["small"][method]["median_ms"]
        rm = medium["median_ms"] / gma["medium"][method]["median_ms"]
        rows.append((short_label, method, library, rs, rm))

    ratios = [v for _, _, _, rs, rm in rows for v in (rs, rm) if math.isfinite(v)]
    xmax = max(2.0, math.ceil(max(ratios) * 1.12))
    step = 1 if xmax <= 8 else (2 if xmax <= 20 else 5)

    def sx(value: float) -> float:
        return left + value / xmax * plot_w

    row_h = plot_h / len(rows)
    bar_h = 12.5
    gap = 5.0
    parts = [
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="外部对照耗时比">',
        f'<rect x="0" y="0" width="{width}" height="{height}" fill="#ffffff"/>',
    ]
    tick = 0.0
    while tick <= xmax + 1e-9:
        x = sx(tick)
        parts.append(f'<line x1="{x:.1f}" y1="{top - 8}" x2="{x:.1f}" y2="{height - bottom}" class="grid-line"/>')
        parts.append(f'<text x="{x:.1f}" y="{height - bottom + 20}" class="axis-text" text-anchor="middle">{int(tick)}×</text>')
        tick += step
    one_x = sx(1.0)
    parts.append(
        f'<line x1="{one_x:.1f}" y1="{top - 6}" x2="{one_x:.1f}" y2="{height - bottom}" class="ref-line"/>'
    )
    parts.append(f'<text x="{one_x + 5:.1f}" y="{top + 2}" class="ref-label">同速 1×</text>')
    parts.append(
        f'<text x="{left + plot_w / 2:.1f}" y="{height - 12}" class="axis-title" text-anchor="middle">外部库耗时 / GMA 耗时（&gt;1 表示外部库更慢）</text>'
    )

    for idx, (short_label, method, library, rs, rm) in enumerate(rows):
        center = top + idx * row_h + row_h / 2
        parts.append(
            f'<text x="{left - 12}" y="{center + 4:.1f}" class="method-label small" text-anchor="end">{esc(short_label)}</text>'
        )
        for scenario, value, color, dy in (
            ("small", rs, COLORS["small"], -bar_h - gap / 2),
            ("medium", rm, COLORS["medium"], gap / 2),
        ):
            x1 = sx(value)
            y = center + dy
            parts.append(
                f'<rect x="{left}" y="{y:.1f}" width="{max(x1 - left, 1.2):.1f}" height="{bar_h}" rx="3" fill="{color}" opacity="0.93">'
                f'<title>{esc(method)} · {esc(library)} · {scenario}: {value:.2f}×</title></rect>'
            )
            parts.append(
                f'<text x="{x1 + 6:.1f}" y="{y + bar_h - 2:.1f}" class="value-label">{value:.2f}×</text>'
            )
    parts.append("</svg>")
    return "".join(parts)


def chart_scatter(gma) -> str:
    width, height = 980, 438
    gap_x = 18
    panel_w = (width - gap_x - 20) / 2
    parts = [
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="GMA 精度与速度分布">',
        '<rect x="0" y="0" width="980" height="438" fill="#ffffff"/>',
    ]
    for panel_idx, scenario in enumerate(("small", "medium")):
        x0 = 10 + panel_idx * (panel_w + gap_x)
        plot_left = x0 + 58
        plot_top = 62
        plot_w = panel_w - 78
        plot_h = height - plot_top - 52
        lo, hi = 0.1, 100000.0
        log_lo, log_hi = math.log10(lo), math.log10(hi)
        ymax = 4.0

        def sx(value: float) -> float:
            return plot_left + (math.log10(value) - log_lo) / (log_hi - log_lo) * plot_w

        def sy(value: float) -> float:
            return plot_top + plot_h - value / ymax * plot_h

        title = "小规模：200 点 / 64×64" if scenario == "small" else "中规模：400 点 / 96×96"
        color = COLORS[scenario]
        parts.append(f'<text x="{x0 + 10}" y="28" class="panel-title">{title}</text>')
        parts.append(
            f'<text x="{x0 + 10}" y="46" class="panel-subtitle">越靠左上：越快、误差越低</text>'
        )
        for tick in (0.1, 1, 10, 100, 1000, 10000, 100000):
            x = sx(tick)
            parts.append(
                f'<line x1="{x:.1f}" y1="{plot_top - 8}" x2="{x:.1f}" y2="{plot_top + plot_h}" class="grid-line"/>'
            )
            label = {0.1: "0.1", 1: "1", 10: "10", 100: "100", 1000: "1k", 10000: "10k", 100000: "100k"}[tick]
            parts.append(f'<text x="{x:.1f}" y="{plot_top + plot_h + 18}" class="axis-text" text-anchor="middle">{label}</text>')
        for tick in (0, 1, 2, 3, 4):
            y = sy(tick)
            parts.append(
                f'<line x1="{plot_left}" y1="{y:.1f}" x2="{plot_left + plot_w}" y2="{y:.1f}" class="grid-line"/>'
            )
            parts.append(f'<text x="{plot_left - 8}" y="{y + 4:.1f}" class="axis-text" text-anchor="end">{tick}</text>')
        parts.append(
            f'<text x="{plot_left + plot_w / 2:.1f}" y="{height - 10}" class="axis-title" text-anchor="middle">耗时 (ms，log)</text>'
        )
        parts.append(
            f'<text x="{x0 + 12}" y="{plot_top - 16}" class="axis-title" text-anchor="start">RMSE</text>'
        )
        for method, row in gma[scenario].items():
            cx = sx(row["median_ms"])
            cy = sy(row["rmse"])
            dx, dy, anchor = LABEL_POS[scenario].get(method, (7, -6, "start"))
            parts.append(
                f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5.5" fill="{color}" stroke="#ffffff" stroke-width="1.5" opacity="0.95">'
                f'<title>{esc(method)} · {scenario}: {fmt_num(row["median_ms"])} ms, RMSE {row["rmse"]:.4f}</title></circle>'
            )
            parts.append(
                f'<text x="{cx + dx:.1f}" y="{cy + dy:.1f}" class="point-label" text-anchor="{anchor}">{esc(method)}</text>'
            )
    parts.append("</svg>")
    return "".join(parts)


COLOR_VALUE_STOPS = [
    (0.00, (68, 1, 84)),
    (0.25, (59, 82, 139)),
    (0.50, (33, 145, 140)),
    (0.75, (94, 201, 98)),
    (1.00, (253, 231, 37)),
]
COLOR_ERROR_STOPS = [
    (0.00, (255, 247, 236)),
    (0.25, (254, 224, 139)),
    (0.50, (253, 174, 97)),
    (0.75, (244, 109, 67)),
    (1.00, (165, 15, 21)),
]

METHOD_TAGS = {
    "nearest": "最近邻赋值",
    "idw": "12 近邻幂律 IDW",
    "rbf": "局部薄板样条 RBF",
    "b_spline": "双样条曲面拟合",
    "trend": "一阶趋势面",
    "kriging": "普通克里金",
    "natural_neighbor": "自然邻域",
    "anusplin": "薄盘样条（GCV）",
}


def _gradient_css(stops) -> str:
    return "linear-gradient(90deg," + ",".join(
        f"rgb({r},{g},{b}) {int(round(pos * 100))}%" for pos, (r, g, b) in stops
    ) + ")"


def _color_table(t: np.ndarray, stops) -> np.ndarray:
    t = np.where(np.isfinite(t), t, 0.0)
    ts = np.asarray([s[0] for s in stops], dtype=float)
    cs = np.asarray([s[1] for s in stops], dtype=float)
    out = np.empty(t.shape + (3,), dtype=np.uint8)
    for i in range(3):
        out[..., i] = np.clip(np.interp(t, ts, cs[:, i]), 0, 255).astype(np.uint8)
    return out


def _encode_grid(arr, vmin: float, vmax: float, stops, size: int = 300, gamma: float = 1.0) -> str:
    arr = np.asarray(arr, dtype=float)
    t = np.clip((arr - vmin) / max(vmax - vmin, 1e-9), 0.0, 1.0)
    if gamma != 1.0:
        t = t ** gamma
    rgb = _color_table(t, stops)
    rgb[~np.isfinite(arr)] = (206, 210, 214)
    img = Image.fromarray(rgb, "RGB")
    resample = getattr(Image, "Resampling", Image).BILINEAR
    img = img.resize((size, size), resample)
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def _colorbar(stops, lo: float, hi: float, caption: str) -> str:
    return (
        '<div class="colorbar">'
        f'<span>{lo:.2f}</span>'
        f'<div class="cbar" style="background:{_gradient_css(stops)}"></div>'
        f'<span>{hi:.2f}</span><em>{esc(caption)}</em></div>'
    )


def spatial_section(gma) -> str:
    """Build spatial-result panels (GMA methods only) from saved grids."""
    gz = np.load(GRID_PATH)
    blocks = []
    scenario_meta = (
        ("small", "小规模", "200 采样点 / 64×64 网格"),
        ("medium", "中规模", "400 采样点 / 96×96 网格"),
    )
    for idx, (scenario, label, desc) in enumerate(scenario_meta):
        truth_grid = np.asarray(gz[f"{scenario}__truth"], dtype=float)
        vmin, vmax = float(np.nanmin(truth_grid)), float(np.nanmax(truth_grid))

        errs = {}
        err_max = 0.0
        for name in GMA_ORDER:
            arr = np.asarray(gz[f"{scenario}__{name}"], dtype=float)
            ref = np.asarray(gz[f"{scenario}__ref__{name}"], dtype=float)
            err = np.abs(arr - ref)
            errs[name] = err
            finite = err[np.isfinite(err)]
            if finite.size:
                err_max = max(err_max, float(np.max(finite)))
        err_max = max(err_max, 1e-6)

        th, tw = truth_grid.shape
        result_cards = [
            '<figure class="sp-card">'
            f'<div class="sp-img"><img src="{_encode_grid(truth_grid, vmin, vmax, COLOR_VALUE_STOPS)}" alt="解析真值场"></div>'
            f'<figcaption><div class="sp-name">truth(x, y)</div>'
            f'<div class="sp-meta">解析真值场 · {th}×{tw}</div></figcaption></figure>'
        ]
        error_cards = []
        for name in GMA_ORDER:
            row = gma[scenario][name]
            arr = np.asarray(gz[f"{scenario}__{name}"], dtype=float)
            h, w = arr.shape
            result_cards.append(
                '<figure class="sp-card">'
                f'<div class="sp-img"><img src="{_encode_grid(arr, vmin, vmax, COLOR_VALUE_STOPS)}" alt="{esc(name)} 插值结果"></div>'
                f'<figcaption><div class="sp-name">{esc(name)}<span class="sp-tag">{esc(METHOD_TAGS.get(name, ""))}</span></div>'
                f'<div class="sp-meta">RMSE {row["rmse"]:.3f} · {fmt_num(row["median_ms"])} ms · {h}×{w}</div>'
                '</figcaption></figure>'
            )
            error_cards.append(
                '<figure class="sp-card">'
                f'<div class="sp-img"><img src="{_encode_grid(errs[name], 0.0, err_max, COLOR_ERROR_STOPS, gamma=0.5)}" alt="{esc(name)} 误差"></div>'
                f'<figcaption><div class="sp-name">{esc(name)}<span class="sp-tag">|插值 − 真值|</span></div>'
                f'<div class="sp-meta">RMSE {row["rmse"]:.3f} · MaxAE {row["maxae"]:.2f} · {h}×{w}</div>'
                '</figcaption></figure>'
            )

        blocks.append(
            f"""
    <article class="chart-card spatial-card">
      <div class="chart-head">
        <div>
          <h3>{label} · 插值结果空间分布</h3>
          <p>{desc}；真值场与 8 个 GMA 方法共用同一色标，可直接比较空间形态。</p>
        </div>
        {_colorbar(COLOR_VALUE_STOPS, vmin, vmax, "插值值域")}
      </div>
      <div class="spatial-grid">{''.join(result_cards)}</div>
      <p class="chart-note">每张图为该方法在目标网格上的插值输出；右下角标注 RMSE、中位耗时与输出网格形状。</p>
    </article>
    <details class="spatial-details"{' open' if idx == 0 else ''}>
      <summary>{label} · 误差空间分布 |插值 − 真值|（统一误差色标 0–{err_max:.2f}，√比例）</summary>
      <div class="spatial-details-bar">{_colorbar(COLOR_ERROR_STOPS, 0.0, err_max, "误差色标（√比例，放大低误差差异）")}</div>
      <div class="spatial-grid">{''.join(error_cards)}</div>
    </details>
"""
        )
    return "".join(blocks)


def table_gma(gma) -> str:
    methods = sorted(gma["small"], key=lambda m: gma["small"][m]["median_ms"])
    out = [
        '<div class="table-wrap"><table>',
        '<thead><tr>',
        '<th>GMA 方法</th>',
        '<th class="num">小规模中位 (ms)</th>',
        '<th class="num">中规模中位 (ms)</th>',
        '<th class="num">RMSE 小</th>',
        '<th class="num">RMSE 中</th>',
        '<th class="num">MAE 小</th>',
        '<th class="num">MAE 中</th>',
        '<th class="num">有效值比</th>',
        '<th>输出形状（小 / 中）</th>',
        '<th>状态</th>',
        '</tr></thead><tbody>',
    ]
    for method in methods:
        small = gma["small"][method]
        medium = gma["medium"][method]
        out.extend(
            [
                "<tr>",
                f'<td class="mono-cell">{esc(method)}</td>',
                f'<td class="num">{fmt_num(small["median_ms"])}</td>',
                f'<td class="num">{fmt_num(medium["median_ms"])}</td>',
                f'<td class="num">{small["rmse"]:.3f}</td>',
                f'<td class="num">{medium["rmse"]:.3f}</td>',
                f'<td class="num">{small["mae"]:.3f}</td>',
                f'<td class="num">{medium["mae"]:.3f}</td>',
                f'<td class="num">{small["valid_ratio"]:.3f} / {medium["valid_ratio"]:.3f}</td>',
                f'<td>{esc(small["shape"])} / {esc(medium["shape"])}</td>',
                '<td><span class="status-dot"></span>ok</td>',
                "</tr>",
            ]
        )
    out.append("</tbody></table></div>")
    return "".join(out)


def table_external(gma, external, scenario: str) -> str:
    out = [
        '<div class="table-wrap"><table>',
        '<thead><tr>',
        '<th>GMA 方法</th>',
        '<th>外部对照</th>',
        '<th>等价性</th>',
        '<th class="num">GMA 中位 (ms)</th>',
        '<th class="num">外部中位 (ms)</th>',
        '<th class="num">外部 / GMA</th>',
        '<th class="num">GMA RMSE</th>',
        '<th class="num">外部 RMSE</th>',
        '<th>状态</th>',
        '</tr></thead><tbody>',
    ]
    for method, library, _ in PAIR_ORDER:
        row = external[scenario][(method, library)]
        base = gma[scenario][method]
        ratio = row["median_ms"] / base["median_ms"]
        out.extend(
            [
                "<tr>",
                f'<td class="mono-cell">{esc(method)}</td>',
                f'<td>{esc(library)}</td>',
                f'<td>{badge(row["equivalence"])}</td>',
                f'<td class="num">{fmt_num(base["median_ms"])}</td>',
                f'<td class="num">{fmt_num(row["median_ms"])}</td>',
                f'<td class="num {"ratio-strong" if ratio > 2 else ""}">{fmt_ratio(ratio)}</td>',
                f'<td class="num">{base["rmse"]:.3f}</td>',
                f'<td class="num">{row["rmse"]:.3f}</td>',
                '<td><span class="status-dot"></span>ok</td>',
                "</tr>",
            ]
        )
    out.append("</tbody></table></div>")
    return "".join(out)


def build_html(rows, gma, external) -> str:
    small_fast = min(gma["small"], key=lambda m: gma["small"][m]["median_ms"])
    medium_fast = min(gma["medium"], key=lambda m: gma["medium"][m]["median_ms"])
    small_slow = max(gma["small"], key=lambda m: gma["small"][m]["median_ms"])
    medium_slow = max(gma["medium"], key=lambda m: gma["medium"][m]["median_ms"])
    small_best = min(gma["small"], key=lambda m: gma["small"][m]["rmse"])
    medium_best = min(gma["medium"], key=lambda m: gma["medium"][m]["rmse"])
    best_value = small_best if small_best == medium_best else f"{small_best} → {medium_best}"
    nn_growth = gma["medium"]["natural_neighbor"]["median_ms"] / gma["small"]["natural_neighbor"]["median_ms"]
    rbf_growth = gma["medium"]["rbf"]["median_ms"] / gma["small"]["rbf"]["median_ms"]

    css = r"""
:root {
  --bg: #f3f1ec;
  --paper: #ffffff;
  --ink: #17212b;
  --muted: #64707c;
  --line: #e3e0d8;
  --navy: #102a43;
  --navy-2: #173b5e;
  --blue: #2563eb;
  --teal: #0d9488;
  --amber: #b45309;
  --red: #b42318;
  --soft-blue: #eef4ff;
  --soft-teal: #e9f8f6;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif;
  font-size: 15px;
  line-height: 1.68;
  -webkit-font-smoothing: antialiased;
}
.hero {
  position: relative;
  overflow: hidden;
  padding: 64px 24px 84px;
  color: #fff;
  background:
    radial-gradient(circle at 82% 6%, rgba(37, 99, 235, 0.36), transparent 36%),
    radial-gradient(circle at 8% 90%, rgba(13, 148, 136, 0.22), transparent 34%),
    linear-gradient(135deg, #0a1c2e 0%, #123553 55%, #16466b 100%);
}
.hero::before {
  content: "";
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(rgba(255, 255, 255, 0.045) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255, 255, 255, 0.045) 1px, transparent 1px);
  background-size: 44px 44px;
  mask-image: linear-gradient(180deg, rgba(0,0,0,0.95), rgba(0,0,0,0.18));
}
.hero-inner { position: relative; max-width: 1180px; margin: 0 auto; }
.eyebrow {
  font-size: 12px;
  font-weight: 750;
  letter-spacing: 0.18em;
  color: #9ec3e8;
}
h1 {
  margin: 18px 0 16px;
  font-size: clamp(34px, 5.4vw, 60px);
  line-height: 1.08;
  letter-spacing: -0.035em;
  font-weight: 760;
}
h1 span { color: #a9c8e9; font-weight: 470; }
.lede {
  max-width: 820px;
  margin: 0;
  color: #d5e1ee;
  font-size: 16px;
}
.hero-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 26px;
}
.hero-meta span {
  border: 1px solid rgba(255, 255, 255, 0.2);
  background: rgba(255, 255, 255, 0.07);
  padding: 6px 12px;
  border-radius: 999px;
  font-size: 12.5px;
  color: #eff5fb;
  backdrop-filter: blur(4px);
}
.page { max-width: 1180px; margin: 0 auto; padding: 0 24px 72px; }
.kpi-grid {
  position: relative;
  z-index: 2;
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  margin-top: -56px;
}
.kpi {
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: 18px 18px 16px;
  box-shadow: 0 14px 34px rgba(16, 42, 67, 0.10);
}
.kpi .label {
  color: var(--muted);
  font-size: 11px;
  font-weight: 750;
  letter-spacing: 0.09em;
  text-transform: uppercase;
}
.kpi .value {
  margin-top: 6px;
  font-size: 23px;
  line-height: 1.2;
  font-weight: 760;
  letter-spacing: -0.02em;
}
.kpi .detail { margin-top: 7px; color: var(--muted); font-size: 12.5px; }
.section { margin-top: 42px; }
.section-head {
  display: flex;
  align-items: baseline;
  gap: 12px;
  margin-bottom: 16px;
}
.section-num {
  color: var(--amber);
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 12px;
  font-weight: 800;
  letter-spacing: 0.08em;
}
h2 { margin: 0; font-size: 24px; letter-spacing: -0.02em; }
.section-sub { margin: -6px 0 18px; color: var(--muted); font-size: 13.5px; }
.insight-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}
.insight {
  background: var(--paper);
  border: 1px solid var(--line);
  border-left: 4px solid var(--blue);
  border-radius: 12px;
  padding: 17px 18px 15px;
}
.insight:nth-child(2n) { border-left-color: var(--teal); }
.insight h3 { margin: 0 0 6px; font-size: 15px; letter-spacing: -0.01em; }
.insight p { margin: 0; color: #405061; font-size: 13.5px; }
.insight strong { color: var(--ink); }
.setup-grid {
  display: grid;
  grid-template-columns: 1.1fr 0.9fr;
  gap: 16px;
}
.panel {
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: 20px;
}
.panel h3 { margin: 0 0 12px; font-size: 15px; }
.kv {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 8px 18px;
}
.kv-item {
  display: flex;
  justify-content: space-between;
  gap: 10px;
  padding-bottom: 6px;
  border-bottom: 1px dashed #ebe8e0;
  font-size: 12.5px;
}
.kv-item span:first-child { color: var(--muted); }
.kv-item span:last-child { font-weight: 650; font-variant-numeric: tabular-nums; }
.setup-list { margin: 0; padding: 0; list-style: none; }
.setup-list li {
  position: relative;
  padding-left: 18px;
  margin: 7px 0;
  font-size: 13.5px;
  color: #3d4b59;
}
.setup-list li::before {
  content: "";
  position: absolute;
  left: 2px;
  top: 0.72em;
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--blue);
}
.formula {
  margin-top: 14px;
  padding: 12px 14px;
  border-radius: 10px;
  background: #f7f6f2;
  border: 1px solid #e9e6dd;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 12px;
  color: #334155;
  overflow-x: auto;
  white-space: nowrap;
}
.chart-card {
  margin-top: 18px;
  padding: 22px 22px 18px;
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 16px;
  box-shadow: 0 8px 24px rgba(16, 42, 67, 0.05);
}
.chart-head {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 18px;
  margin-bottom: 10px;
}
.chart-head h3 { margin: 0 0 4px; font-size: 18px; letter-spacing: -0.015em; }
.chart-head p { margin: 0; color: var(--muted); font-size: 13px; }
.chart-legend {
  display: flex;
  gap: 14px;
  padding-top: 4px;
  color: #425466;
  font-size: 12px;
  white-space: nowrap;
}
.legend-dot {
  display: inline-block;
  width: 10px;
  height: 10px;
  margin-right: 6px;
  border-radius: 3px;
  vertical-align: -1px;
}
.chart-wrap { overflow-x: auto; }
.chart-wrap svg { display: block; width: 100%; height: auto; min-width: 760px; }
.chart-note {
  margin: 8px 0 0;
  padding-top: 10px;
  border-top: 1px dashed var(--line);
  color: var(--muted);
  font-size: 12.5px;
}
.grid-line { stroke: #e8e5dd; stroke-width: 1; }
.ref-line { stroke: #b42318; stroke-width: 1.4; stroke-dasharray: 5 5; opacity: 0.75; }
.ref-label { fill: #b42318; font-size: 11px; font-weight: 700; }
.axis-text { fill: #6b7785; font-size: 11px; }
.axis-title { fill: #566372; font-size: 11.5px; font-weight: 650; }
.method-label { fill: #263543; font-size: 12.5px; font-weight: 600; }
.method-label.small { font-size: 12px; }
.value-label { fill: #344253; font-size: 10.5px; font-variant-numeric: tabular-nums; }
.panel-title { fill: #17212b; font-size: 13px; font-weight: 750; }
.panel-subtitle { fill: #7a8794; font-size: 11px; }
.point-label { fill: #334155; font-size: 10.5px; font-weight: 600; }
.table-card {
  margin-top: 18px;
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: 20px 20px 14px;
}
.table-card h3 { margin: 0 0 4px; font-size: 16px; }
.table-card .caption { margin: 0 0 12px; color: var(--muted); font-size: 12.5px; }
.table-wrap { overflow-x: auto; border: 1px solid #eae6dc; border-radius: 10px; }
table {
  width: 100%;
  border-collapse: collapse;
  font-size: 12.5px;
  white-space: nowrap;
}
thead th {
  position: sticky;
  top: 0;
  padding: 10px 11px;
  background: #f9f8f4;
  border-bottom: 1px solid #dcd7cb;
  color: #5b6876;
  font-size: 11px;
  font-weight: 750;
  letter-spacing: 0.03em;
  text-align: left;
}
tbody td {
  padding: 9px 11px;
  border-bottom: 1px solid #efede6;
  color: #2d3b48;
  vertical-align: middle;
}
tbody tr:last-child td { border-bottom: 0; }
tbody tr:hover td { background: #f7fbff; }
.num { text-align: right; font-variant-numeric: tabular-nums; }
.mono-cell { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 12px; color: #1d3557; }
.ratio-strong { color: #9a3412; font-weight: 700; }
.status-dot {
  display: inline-block;
  width: 7px;
  height: 7px;
  margin-right: 6px;
  border-radius: 50%;
  background: #0d9488;
  vertical-align: 1px;
}
.badge {
  display: inline-flex;
  align-items: center;
  padding: 2px 7px;
  border: 1px solid transparent;
  border-radius: 999px;
  font-size: 10.5px;
  font-weight: 700;
  line-height: 1.55;
}
.badge.internal { background: #eef2f7; color: #475569; border-color: #dfe6ee; }
.badge.exact { background: #e8f5ee; color: #146c43; border-color: #c9e7d6; }
.badge.closest { background: #eaf2ff; color: #1d4ed8; border-color: #cfe0ff; }
.badge.same { background: #fff6e3; color: #9a5b00; border-color: #f2dba8; }
.badge.not { background: #f1f3f5; color: #53606d; border-color: #dce2e8; }
.badge.global { background: #f3eefe; color: #6d28d9; border-color: #dfd3fb; }
.badge.family { background: #e9f7f6; color: #0f766e; border-color: #c7ebe8; }
.legend-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 10px 16px;
  margin-top: 12px;
}
.legend-item { display: flex; gap: 8px; align-items: flex-start; font-size: 12.5px; color: #465565; }
.legend-item .badge { flex: 0 0 auto; margin-top: 1px; }
.notes-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }
.notes-grid .panel { height: 100%; }
.notes-grid ul { margin: 0; padding-left: 18px; color: #405061; font-size: 13.5px; }
.notes-grid li { margin: 7px 0; }
.spatial-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 14px;
  margin-top: 12px;
}
.sp-card {
  margin: 0;
  padding: 10px 10px 9px;
  background: #fcfbf8;
  border: 1px solid #e8e4da;
  border-radius: 12px;
}
.sp-img {
  aspect-ratio: 1 / 1;
  overflow: hidden;
  border: 1px solid #e2ded3;
  border-radius: 8px;
  background: #e9ecef;
}
.sp-img img { display: block; width: 100%; height: 100%; object-fit: cover; }
.sp-name {
  margin-top: 8px;
  color: #17212b;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 12.5px;
  font-weight: 750;
}
.sp-name .sp-tag {
  margin-left: 7px;
  color: #64707c;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif;
  font-size: 10.5px;
  font-weight: 600;
  white-space: nowrap;
}
.sp-meta {
  margin-top: 2px;
  color: #64707c;
  font-size: 11.5px;
  font-variant-numeric: tabular-nums;
}
.colorbar {
  display: flex;
  align-items: center;
  gap: 8px;
  padding-top: 4px;
  color: #64707c;
  font-size: 11px;
  white-space: nowrap;
}
.colorbar .cbar {
  width: 150px;
  height: 10px;
  border: 1px solid #d8d4c9;
  border-radius: 999px;
}
.colorbar em { font-style: normal; color: #4b5a68; }
.spatial-details {
  margin-top: 14px;
  padding: 14px 18px;
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 14px;
}
.spatial-details summary {
  cursor: pointer;
  color: #263543;
  font-size: 13.5px;
  font-weight: 700;
}
.spatial-details-bar { margin-top: 12px; }
.code-block {
  margin: 8px 0 0;
  padding: 12px 14px;
  overflow-x: auto;
  border-radius: 10px;
  background: #0f2033;
  color: #dbeafe;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 12px;
  line-height: 1.65;
  white-space: pre-wrap;
  overflow-wrap: anywhere;
}
.file-links {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 16px;
}
.file-links a {
  display: inline-flex;
  align-items: center;
  padding: 7px 12px;
  border: 1px solid #d8d4c9;
  border-radius: 8px;
  background: #fbfaf7;
  color: #1d4ed8;
  font-size: 12.5px;
  font-weight: 650;
  text-decoration: none;
}
.file-links a:hover { background: #eff6ff; border-color: #bfdbfe; }
.footer {
  max-width: 1180px;
  margin: 0 auto;
  padding: 0 24px 42px;
  color: #7a8693;
  font-size: 12px;
}
@media (max-width: 960px) {
  .kpi-grid { grid-template-columns: repeat(2, 1fr); }
  .setup-grid, .notes-grid { grid-template-columns: 1fr; }
  .legend-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .spatial-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .colorbar { flex-wrap: wrap; white-space: normal; }
}
@media (max-width: 680px) {
  .hero { padding: 46px 18px 76px; }
  .page { padding: 0 14px 50px; }
  .kpi-grid { grid-template-columns: 1fr; margin-top: -50px; }
  .insight-grid { grid-template-columns: 1fr; }
  .kv { grid-template-columns: 1fr; }
  .legend-grid { grid-template-columns: 1fr; }
  .chart-card { padding: 16px 14px 14px; }
  .chart-head { flex-direction: column; gap: 8px; }
  .footer { padding: 0 14px 30px; }
}
@media print {
  body { background: #fff; }
  .hero { padding: 30px 20px 38px; }
  .page { padding-bottom: 20px; }
  .kpi-grid { margin-top: 16px; }
  .chart-card, .panel, .table-card, .insight { box-shadow: none; break-inside: avoid; }
  .chart-wrap svg { min-width: 0; }
}
"""

    ext_lookup = {
        scenario: {method: external[scenario][(method, library)] for method, library, _ in PAIR_ORDER}
        for scenario in ("small", "medium")
    }
    speed_order = sorted(GMA_ORDER, key=lambda m: gma["small"][m]["median_ms"])
    fast_names = " 与 ".join(f"<strong>{esc(n)}</strong>" for n in speed_order[:2])
    fast_times = " / ".join(f"{gma['small'][n]['median_ms']:.2f}" for n in speed_order[:2])
    rmse_order = sorted(GMA_ORDER, key=lambda m: gma["small"][m]["rmse"])
    second_best = rmse_order[1]
    worst_rmse = rmse_order[-1]
    same_rule_diff = max(
        abs(gma[s][m]["rmse"] - ext_lookup[s][m]["rmse"])
        for s in ("small", "medium")
        for m in ("nearest", "idw", "rbf")
    )
    krig_g, krig_e = gma["small"]["kriging"], ext_lookup["small"]["kriging"]
    krig_ratio_s = krig_e["median_ms"] / krig_g["median_ms"]
    krig_ratio_m = ext_lookup["medium"]["kriging"]["median_ms"] / gma["medium"]["kriging"]["median_ms"]
    bs_g, bs_e = gma["small"]["b_spline"], ext_lookup["small"]["b_spline"]
    nn_g, nn_e = gma["small"]["natural_neighbor"], ext_lookup["small"]["natural_neighbor"]
    bs_growth = gma["medium"]["b_spline"]["median_ms"] / gma["small"]["b_spline"]["median_ms"]
    fastest_value = small_fast if small_fast == medium_fast else f"{small_fast} / {medium_fast}"
    fastest_detail = (
        f"小规模 {gma['small'][small_fast]['median_ms']:.2f} ms · "
        f"中规模 {gma['medium'][medium_fast]['median_ms']:.2f} ms"
    )

    summary_cards = [
        (
            "速度分层清晰",
            f"最快的是 {fast_names}（小规模 {fast_times} ms）；<strong>natural_neighbor</strong> 是明显瓶颈，"
            f"小规模 {fmt_num(gma['small']['natural_neighbor']['median_ms'])} ms，中规模 {fmt_num(gma['medium']['natural_neighbor']['median_ms'])} ms。",
        ),
        (
            "平滑场上的精度排序",
            f"<strong>{esc(small_best)}</strong> 的 RMSE 最低（{gma['small'][small_best]['rmse']:.3f} / {gma['medium'][small_best]['rmse']:.3f}），"
            f"<strong>{esc(second_best)}</strong> 紧随其后（{gma['small'][second_best]['rmse']:.3f} / {gma['medium'][second_best]['rmse']:.3f}）；"
            f"<strong>{esc(worst_rmse)}</strong> 误差最高（{gma['small'][worst_rmse]['rmse']:.3f} / {gma['medium'][worst_rmse]['rmse']:.3f}），一阶趋势面无法表达周期项。",
        ),
        (
            "同规则对照基本重合",
            f"nearest、idw、rbf 与各自同规则外部实现（MetPy nearest、SciPy kNN-IDW、SciPy local RBF）的 RMSE 最大相差 "
            f"{same_rule_diff:.4f}，两种规模下均几乎重合；可直接用它们校验 GMA 实现是否正确。",
        ),
        (
            "最接近等价实现各有取舍",
            f"kriging：GMA 小规模 {fmt_num(krig_g['median_ms'])} ms，PyKrige {fmt_num(krig_e['median_ms'])} ms"
            f"（外部/GMA = {krig_ratio_s:.1f}×，中规模 {krig_ratio_m:.1f}×）；GMA RMSE {krig_g['rmse']:.3f}，"
            f"PyKrige {krig_e['rmse']:.3f}，二者的变差函数与搜索邻域实现不同。"
            f"b_spline：SciPy {fmt_num(bs_e['median_ms'])} ms 更快，但本设置下 RMSE {bs_e['rmse']:.3f}，高于 GMA 的 {bs_g['rmse']:.3f}。",
        ),
        (
            "规模增大的影响",
            f"从 200 点到 400 点、64×64 到 96×96：natural_neighbor 耗时增长 {nn_growth:.2f}×，"
            f"rbf 增长 {rbf_growth:.2f}×；b_spline 约 {bs_growth:.2f}×，trend 基本不变。",
        ),
        (
            "解读边界",
            "以 GMA 8 种插值方法为基准，每种方法只保留一个最接近、同规则的外部对照；"
            "MetPy Cressman/Barnes、全局 RBF 等不同算法不再混入对比。"
            "结果基于固定参数、合成解析场和统一网格，不代表调参后的最优精度。",
        ),
    ]
    summary_html = "".join(
        f'<article class="insight"><h3>{title}</h3><p>{body}</p></article>'
        for title, body in summary_cards
    )

    setup_env = "".join(
        f'<div class="kv-item"><span>{esc(k)}</span><span>{esc(v)}</span></div>' for k, v in ENV
    )

    scenario_rows = []
    for scenario, label in (("small", "小规模"), ("medium", "中规模")):
        row = gma[scenario]["nearest"]
        scenario_rows.append(
            f'<div class="kv-item"><span>{label}</span><span>{row["n_points"]} 点 / {row["grid"]}×{row["grid"]} 网格</span></div>'
        )

    legend_items = [
        ("exact", "直接对应：最近邻赋值，算法一致"),
        ("same-rule helper", "同规则辅助：kNN-IDW（k=12, p=2）/ 局部薄板 RBF（neighbors=12）"),
        ("closest equivalent", "最接近等价：双样条 / 趋势面 / 克里金，实现细节不同"),
        ("exact algorithm family", "同算法族：自然邻域，实现细节不同"),
    ]
    legend_html = "".join(
        f'<div class="legend-item">{badge(key)}<span>{esc(text)}</span></div>'
        for key, text in legend_items
    )

    runtime_chart = chart_runtime(gma)
    rmse_chart = chart_rmse(gma)
    ratio_chart = chart_external_ratio(gma, external)
    scatter_chart = chart_scatter(gma)
    spatial_html = spatial_section(gma)

    html_doc = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>GMA 插值方法性能与误差对比报告</title>
<style>{css}</style>
</head>
<body>
<header class="hero">
  <div class="hero-inner">
    <div class="eyebrow">INTERPOLATION BENCHMARK · 2026-12-15</div>
    <h1>GMA 插值方法<br><span>空间结果与性能基准报告</span></h1>
    <p class="lede">以 GMA 8 种空间插值方法为基准，在统一合成场和统一目标网格上输出各方法插值结果图、误差分布与耗时对比；每种方法仅配一个最接近的同规则外部对照（MetPy / SciPy / PyKrige / NumPy）。</p>
    <div class="hero-meta">
      <span>8 种 GMA 方法</span>
      <span>7 个同规则外部对照</span>
      <span>2 档网格</span>
      <span>30 条记录全部成功</span>
    </div>
  </div>
</header>

<main class="page">
  <section class="kpi-grid" aria-label="关键指标">
    <article class="kpi">
      <div class="label">最快方法</div>
      <div class="value">{esc(fastest_value)}</div>
      <div class="detail">{esc(fastest_detail)}（中位耗时）</div>
    </article>
    <article class="kpi">
      <div class="label">精度最高</div>
      <div class="value">{esc(best_value)}</div>
      <div class="detail">RMSE {gma['small'][small_best]['rmse']:.3f} → {gma['medium'][medium_best]['rmse']:.3f}（两档均最低）</div>
    </article>
    <article class="kpi">
      <div class="label">主要瓶颈</div>
      <div class="value">{esc(small_slow)}</div>
      <div class="detail">{fmt_num(gma['small'][small_slow]['median_ms'] / 1000)} s → {fmt_num(gma['medium'][medium_slow]['median_ms'] / 1000)} s</div>
    </article>
    <article class="kpi">
      <div class="label">外部对照</div>
      <div class="value">7 项 / 场景</div>
      <div class="detail">每个 GMA 方法 1 个同规则对照</div>
    </article>
  </section>

  <section class="section" id="summary">
    <div class="section-head"><span class="section-num">01</span><h2>结论摘要</h2></div>
    <p class="section-sub">先看速度、精度、同规则对照和需要谨慎解读的部分。</p>
    <div class="insight-grid">{summary_html}</div>
  </section>

  <section class="section" id="setup">
    <div class="section-head"><span class="section-num">02</span><h2>实验设置与口径</h2></div>
    <p class="section-sub">所有方法共用同一批采样点、同一目标网格和同一解析真值场。</p>
    <div class="setup-grid">
      <article class="panel">
        <h3>运行环境与场景</h3>
        <div class="kv">{setup_env}{"".join(scenario_rows)}</div>
        <div class="formula">truth(x,y) = 15 + 5·sin(2πx/L)·cos(2πy/L) + 2·sin(2π(x+y)/L) + 8e-4·x + 4e-4·y，L=10000 m</div>
      </article>
      <article class="panel">
        <h3>计时与对照规则</h3>
        <ul class="setup-list">
          <li>固定随机种子；目标范围 0–10000 m，分辨率 {fmt_num(10000 / 64, 1)} m（小）与 {fmt_num(10000 / 96, 1)} m（中）；所有方法在同一批采样点、同一目标网格、同一解析真值场上求值。</li>
          <li>每个方法预热 1 次，正式计时 3 次，取中位数；GMA 耗时包含网格构建。</li>
          <li>每种 GMA 方法仅配 1 个最接近的同规则外部对照：nearest→MetPy nearest；idw→SciPy kNN-IDW（k=12, p=2）；rbf→SciPy local thin-plate RBF（neighbors=12）；b_spline→SciPy bisplrep；trend→NumPy 多项式最小二乘；kriging→PyKrige OrdinaryKriging；natural_neighbor→MetPy natural neighbor；anusplin 无同规则对照，仅做 GMA 内部基准。</li>
          <li>外部方法在与 GMA 返回网格完全相同的格元中心点上计算并 reshape；非等价实现（Cressman / Barnes、全局 RBF）不纳入对比。</li>
          <li>空间结果图使用统一值域色标，误差图使用统一误差色标；natural_neighbor 的输出形状与其他方法不同，已在其面板标注。</li>
        </ul>
      </article>
    </div>
  </section>

  <section class="section" id="spatial">
    <div class="section-head"><span class="section-num">03</span><h2>空间插值结果图</h2></div>
    <p class="section-sub">GMA 8 种方法在同一输入点集上的插值结果栅格与误差分布；真值场用于对照。每张面板下方标注 RMSE、中位耗时与输出网格形状。</p>
    {spatial_html}
  </section>

  <section class="section" id="charts">
    <div class="section-head"><span class="section-num">04</span><h2>性能与误差图表</h2></div>
    <p class="section-sub">横轴/纵轴含义见各图注释；蓝色为小规模，青绿色为中规模。</p>

    <article class="chart-card">
      <div class="chart-head">
        <div>
          <h3>GMA 运行时间横比（对数刻度）</h3>
          <p>中位耗时，越短越快；natural_neighbor 单独落在秒级区间。</p>
        </div>
        <div class="chart-legend">
          <span><i class="legend-dot" style="background:{COLORS['small']}"></i>小规模 200 点 / 64×64</span>
          <span><i class="legend-dot" style="background:{COLORS['medium']}"></i>中规模 400 点 / 96×96</span>
        </div>
      </div>
      <div class="chart-wrap">{runtime_chart}</div>
      <p class="chart-note">对数横轴。natural_neighbor 从 {fmt_num(gma['small']['natural_neighbor']['median_ms'])} ms 增至 {fmt_num(gma['medium']['natural_neighbor']['median_ms'])} ms（{nn_growth:.2f}×）；rbf 从 {fmt_num(gma['small']['rbf']['median_ms'])} ms 增至 {fmt_num(gma['medium']['rbf']['median_ms'])} ms（{rbf_growth:.2f}×）。</p>
    </article>

    <article class="chart-card">
      <div class="chart-head">
        <div>
          <h3>GMA 内部 RMSE 对比</h3>
          <p>相对解析真值场的 RMSE，越低越好；按小规模 RMSE 升序排列。</p>
        </div>
        <div class="chart-legend">
          <span><i class="legend-dot" style="background:{COLORS['small']}"></i>小规模</span>
          <span><i class="legend-dot" style="background:{COLORS['medium']}"></i>中规模</span>
        </div>
      </div>
      <div class="chart-wrap">{rmse_chart}</div>
      <p class="chart-note">{esc(small_best)} 与 {esc(second_best)} 是两档场景中 RMSE 最低的两个方法；{esc(worst_rmse)} 的误差约为 {gma['small'][worst_rmse]['rmse']:.2f}，明显高于其他方法。</p>
    </article>

    <article class="chart-card">
      <div class="chart-head">
        <div>
          <h3>外部对照耗时比（外部 / GMA）</h3>
          <p>比值大于 1 表示外部库更慢，小于 1 表示外部库更快。</p>
        </div>
        <div class="chart-legend">
          <span><i class="legend-dot" style="background:{COLORS['small']}"></i>小规模</span>
          <span><i class="legend-dot" style="background:{COLORS['medium']}"></i>中规模</span>
        </div>
      </div>
      <div class="chart-wrap">{ratio_chart}</div>
      <p class="chart-note">虚线为同速 1×。每种 GMA 方法只保留一个最接近的同规则对照：nearest / idw / rbf 与对应外部实现几乎逐位一致；kriging 与 PyKrige、b_spline 与 SciPy bisplrep、trend 与 NumPy 最小二乘属于最接近等价或同规则实现。</p>
    </article>

    <article class="chart-card">
      <div class="chart-head">
        <div>
          <h3>精度—速度分布</h3>
          <p>左侧小规模，右侧中规模；理想位置为左上角。</p>
        </div>
        <div class="chart-legend">
          <span><i class="legend-dot" style="background:{COLORS['small']}"></i>小规模</span>
          <span><i class="legend-dot" style="background:{COLORS['medium']}"></i>中规模</span>
        </div>
      </div>
      <div class="chart-wrap">{scatter_chart}</div>
      <p class="chart-note">横轴为对数刻度的中位耗时，纵轴为 RMSE。rbf、anusplin 位于左下区域；natural_neighbor 位于最右侧但 RMSE 处于中低水平。</p>
    </article>
  </section>

  <section class="section" id="results">
    <div class="section-head"><span class="section-num">05</span><h2>结果表</h2></div>
    <p class="section-sub">报告中的所有数值均来自同一次完整运行；原始数据见文末 CSV 链接。</p>

    <article class="table-card">
      <h3>GMA 内部结果</h3>
      <p class="caption">按小规模中位耗时升序排列；有效值比均为 1.000。</p>
      {table_gma(gma)}
    </article>

    <article class="table-card">
      <h3>外部对照：小规模（200 点 / 64×64）</h3>
      <p class="caption">外部方法在 GMA 返回的同一组格元中心点上计时；GMA 耗时包含网格构建。</p>
      {table_external(gma, external, 'small')}
    </article>

    <article class="table-card">
      <h3>外部对照：中规模（400 点 / 96×96）</h3>
      <p class="caption">中规模下 PyKrige 与自然邻域的耗时增长更明显。</p>
      {table_external(gma, external, 'medium')}
    </article>

    <div class="legend-grid">{legend_html}</div>
  </section>

  <section class="section" id="notes">
    <div class="section-head"><span class="section-num">06</span><h2>说明与复现</h2></div>
    <p class="section-sub">结论的适用范围、对照含义与复现命令。</p>
    <div class="notes-grid">
      <article class="panel">
        <h3>如何解读</h3>
        <ul>
          <li>本测试使用固定种子和固定参数；调参后的精度与耗时可能显著变化。</li>
          <li>合成场平滑且带周期项，有利于平滑插值方法；真实站点数据包含噪声、聚集和缺测，结果会不同。</li>
          <li>GMA 计时包含网格对象构建，外部方法在与 GMA 格元中心完全一致的坐标上计时；这是“公开 API 端到端”的口径，不是纯核函数速度。</li>
          <li>本报告不纳入不同算法的对照（如 MetPy Cressman/Barnes 半径权重 IDW、全局 RBF）。剩余对照中，kriging / b_spline / natural_neighbor 与外部实现仍存在变差函数、权重或边界处理差异，不能视为逐位一致。</li>
          <li>natural_neighbor 输出形状为 {esc(gma['small']['natural_neighbor']['shape'])} / {esc(gma['medium']['natural_neighbor']['shape'])}，与其他方法的 64×64 / 96×96 略有边界差异，但有效值比仍为 1.000。</li>
        </ul>
      </article>
      <article class="panel">
        <h3>复现命令</h3>
        <pre class="code-block">C:\\Users\\suppe\\anaconda3\\python.exe D:\\github\\gma\\benchmark\\interp_benchmark.py --scenario all</pre>
        <p class="caption" style="margin:10px 0 0;color:var(--muted);font-size:12.5px;">脚本会自动预加载 Anaconda base 的匹配 OpenSSL DLL，再导入 gma.smc。完整报告由 CSV 生成。</p>
        <div class="file-links">
          <a href="interp_benchmark_results.csv">原始结果 CSV</a>
          <a href="interp_benchmark_grids.npz">空间结果网格数据</a>
          <a href="interp_benchmark.py">基准脚本</a>
          <a href="interp_benchmark_report.md">Markdown 报告</a>
        </div>
      </article>
    </div>
  </section>
</main>

<footer class="footer">
  报告生成：2026-12-15 · 数据：interp_benchmark_results.csv · 环境：Anaconda base Python 3.12.3 / gma 3.0.3
</footer>
</body>
</html>
"""
    return html_doc


def main() -> None:
    rows, gma, external = read_data()
    HTML_PATH.write_text(build_html(rows, gma, external), encoding="utf-8")
    print(f"Wrote {HTML_PATH}")


if __name__ == "__main__":
    main()
