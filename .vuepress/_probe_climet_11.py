# -*- coding: utf-8 -*-
"""探针11：反推 SWAP 权重形式与 CWDI 亏缺分组算法。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np

np.set_printoptions(precision=6, suppress=True)

# ---------------- SWAP ----------------
# 构造：365 天周期，30 年，每天 P = A + B*doy + c*year
NY, ND = 30, 365
doy = np.tile(np.arange(1, ND + 1), NY)
yr = np.repeat(np.arange(NY), ND)
A, B, c = 10.0, 0.01, 2.0
p = A + B * doy + c * yr
r = np.asarray(climet.index.SWAP(p, axis=0)).ravel()
print('=== SWAP 反推 ===')
print('len in/out:', len(p), r.shape, 'nan count:', np.isnan(r).sum())
# 同一日历日分组：(P - mean)/std
mean_g = np.zeros(ND); std_g = np.zeros(ND)
for d in range(ND):
    v = p[d::ND]
    mean_g[d] = v.mean(); std_g[d] = v.std(ddof=1)
z = (p - np.tile(mean_g, NY)) / np.tile(std_g, NY)   # 标准化距平，按年递增
valid = ~np.isnan(r)
print('z[0:5]', z[:5], 'std check', std_g[:3])
print('r[60:65]', r[60:65], 'z[60:65]', z[60:65])
# 若 SWAP_t = sum_{j=0..N-1} w_j * z[t-j]，用卷积反推 w
N = 44
t = 3000
zs = z[t - N + 1: t + 1][::-1]   # z[t], z[t-1], ...
for cand in ([0.9 ** j for j in range(N)],
             [0.9 ** (j + 1) for j in range(N)],
             [0.9 ** (N - 1 - j) for j in range(N)]):
    print('  dot w·z =', np.dot(cand, zs), ' gma =', r[t])
# 直接解线性方程组：由多天的 r 反推 w（取 N=44，用 44 个方程）
rows = []
vals = []
for t in range(N - 1, len(p)):
    if np.isnan(r[t]):
        continue
    rows.append(z[t - N + 1: t + 1][::-1])
    vals.append(r[t])
    if len(rows) >= 200:
        break
A_ = np.array(rows); b_ = np.array(vals)
w, res, rank, sv = np.linalg.lstsq(A_, b_, rcond=None)
pred = A_ @ w
print('  解出的 w (前 8):', w[:8])
print('  w 比值 w[i]/w[0]:', (w[:8] / w[0]))
print('  0.9^j 参考       :', np.array([0.9 ** j for j in range(8)]) / 0.9 ** 0)
print('  拟合残差 max:', np.abs(pred - b_).max())

# ---------------- CWDI ----------------
print()
print('=== CWDI 反推 ===')
# 构造：前 49 天无亏缺，然后连续 L 天亏缺（P=0, ETC=1），再 49 天无亏缺
for L in (1, 5, 10, 11, 20, 25, 30, 45, 50):
    n = 200
    pr = np.full(n, 10.0)
    etc = np.full(n, 0.0)
    pr[100:100 + L] = 0.0
    etc[100:100 + L] = 1.0
    out = np.asarray(climet.index.CWDI(pr, etc, axis=0)).ravel()
    idx = np.where(~np.isnan(out))[0]
    print(f'  L={L:3d} -> 有值位置 {idx[:6]}  值 {out[idx][:6]}')
