# -*- coding: utf-8 -*-
"""探针13：反推 Buishand 各统计量 / SNHT 的 T 公式 / SWAP 权重。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import math

np.set_printoptions(precision=6, suppress=True)

print('=== Buishand 反推（简单序列）===')
tests = {
    '1..6': np.arange(1., 7.),
    '1..6 +shift': np.array([1., 2., 3., 4., 5., 10.]),
    'step': np.array([1., 1., 1., 1., 5., 5., 5., 5.]),
    'noisy': np.array([2., 4., 3., 5., 9., 6.]),
}
for name, x in tests.items():
    out = {}
    for m in ('Q', 'Range', 'LL Ration', 'U'):
        res = climet.diagnosis.Buishand(x, axis=0, method=m)
        out[m] = (res._fields[0], getattr(res, res._fields[0]), res.loc)
    n = len(x); xb = x.mean()
    S = np.cumsum(x - xb)
    k = np.arange(1, n + 1)
    Sadj = S - k * xb
    cand = {
        'Q= max|S|/sqrt(n)': np.max(np.abs(S)) / math.sqrt(n),
        'Q= max|Sadj|/sqrt(n)': np.max(np.abs(Sadj)) / math.sqrt(n),
        'Q= max|S|/n': np.max(np.abs(S)) / n,
        'Q= max|S|/k': np.max(np.abs(S) / k),
        'R=(maxS-minS)/sqrt(n)': (S.max() - S.min()) / math.sqrt(n),
        'LL=max|S|/k^2': np.max(np.abs(S) / k ** 2),
        'LL=max|Sadj|/k^2': np.max(np.abs(Sadj) / k ** 2),
        'LL=max|S|/k(k+1)': np.max(np.abs(S) / (k * (k + 1))),
        'U=max|(n-2k)S/(k(n-k))|': np.max(np.abs((n - 2 * k) * S / (k * (n - k)))),
        'U=max|(n-2k)Sadj/(k(n-k))|': np.max(np.abs((n - 2 * k) * Sadj / (k * (n - k)))),
        'U=max|(n-2k)S/(n^2)': np.max(np.abs((n - 2 * k) * S / (n ** 2))),
    }
    print(f'--- {name} (n={n}, x̄={xb})')
    for m, r in out.items():
        print(f'   gma {m:10s} -> {r}')
    for c, v in cand.items():
        print(f'      cand {c:30s} = {v:.6f}')

print()
print('=== SNHT 验证（正值序列）===')
for name, x in (('step', np.array([1., 2., 3., 4., 9., 10., 11., 12.])),
                 ('ramp', np.arange(1., 13.))):
    g = climet.diagnosis.SNHT(x, axis=0)
    n = len(x); xm = x.mean()
    den = np.sum((x - xm) ** 2 / xm)
    cands = {}
    for kk in range(1, n):
        x1, x2 = x[:kk], x[kk:]
        m1, m2 = x1.mean(), x2.mean()
        t1 = (np.sum((x1 - m1) ** 2 / m1) + np.sum((x2 - m2) ** 2 / m2)) / den
        t2 = (np.sum((x1 - m1) ** 2 / m1) + np.sum((x2 - m2) ** 2 / m2)) / (n * xm)
        t3 = (kk * m1 + (n - kk) * m2) / n
        cands[kk] = (t1, t2)
    best1 = max(cands, key=lambda kk: cands[kk][0])
    best2 = max(cands, key=lambda kk: cands[kk][1])
    print(f'  {name}: gma={g}  maxT1(k={best1})={cands[best1][0]:.6f}  '
          f'maxT2(k={best2})={cands[best2][1]:.6f}')

print()
print('=== SWAP 权重（用 gma 的逐日 SPI 作 x）===')
NY, ND = 30, 365
doy = np.tile(np.arange(1, ND + 1), NY)
yr = np.repeat(np.arange(NY), ND)
p = 10.0 + 0.01 * doy + 2.0 * yr
r = np.asarray(climet.index.SWAP(p, axis=0)).ravel()
spi = np.asarray(climet.index.SPI(p, axis=0, scale=1, periodicity=365)).ravel()
print('SWAP nan:', np.isnan(r).sum(), ' SPI nan:', np.isnan(spi).sum())
N = 44
rows, vals = [], []
for t in range(N - 1, len(p)):
    if np.isnan(r[t]) or np.isnan(spi[t - N + 1:t + 1]).any():
        continue
    rows.append(spi[t - N + 1: t + 1][::-1])
    vals.append(r[t])
    if len(rows) >= 300:
        break
A_ = np.array(rows); b_ = np.array(vals)
w, *_ = np.linalg.lstsq(A_, b_, rcond=None)
print('解出权重 w[:6]:', w[:6])
print('w 归一化后:', (w / w.sum())[:6], ' sum =', w.sum())
print('参考 0.9^j 归一化:', (np.array([0.9 ** j for j in range(N)]) / np.sum([0.9 ** j for j in range(N)]))[:6])
print('拟合残差 max:', np.abs(A_ @ w - b_).max(), ' 目标量级:', np.abs(b_).mean())
