# -*- coding: utf-8 -*-
"""第八阶段：Thornthwaite 的 L 反解 + MannKendall UF/UB + SWAP 权重。"""
import sys, os, csv
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np

SEP = '=' * 78
DATA = r'D:\github\gma\.vuepress\public\data'
rows = list(csv.DictReader(open(os.path.join(DATA, 'monthly_ERA5_1991-2020.csv'),
                                newline='', encoding='utf-8')))
pr = np.array([float(r['pr']) for r in rows])
tm = np.array([float(r['tmean']) for r in rows])
lat = 43.8256
mnum = np.array([int(r['date'][5:7]) for r in rows])

print(SEP); print('A. Thornthwaite：反解 gma 用的 a 与 L'); print(SEP)
pet = np.asarray(climet.et0.Thornthwaite(tm, lat=lat, axis=0,
                                          start_year=1991, start_month=1)).ravel()
P = pet.reshape(30, 12)
Tm = np.maximum(tm.reshape(30, 12), 0.0)
N = np.tile(np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], float), (30, 1))
I = np.sum((Tm / 5.0) ** 1.514, axis=1)

# 逐月反解 L：P = 16 (10T/I)^a (L/12)(N/30)  ->  L = 12 * P / (16 (10T/I)^a (N/30))
for lbl, afun in (('a48 = 6.75e-7 I^3.27 + 0.76', lambda I: 6.75e-7 * I ** 3.27 + 0.76),
                  ('a57 = 6.75e-7I^3-7.71e-5I^2+1.792e-2I+0.49239',
                   lambda I: 6.75e-7 * I ** 3 - 7.71e-5 * I ** 2 + 1.792e-2 * I + 0.49239)):
    a = afun(I)
    base = 16.0 * ((10.0 * Tm) / I[:, None]) ** a[:, None] * (N / 30.0)
    with np.errstate(divide='ignore', invalid='ignore'):
        L = 12.0 * P / base
    ok = np.isfinite(L) & (P > 0)
    Lf = L.ravel(); of = ok.ravel()
    Lm = np.array([np.nanmean(Lf[of & (mnum == m)])
                   if (of & (mnum == m)).any() else np.nan
                   for m in range(1, 13)])
    print('  %-46s 反解 L: 各月均值 %s' % (lbl, np.round(Lm, 3)))
    print('     L 逐年离散: min %.3f max %.3f' % (L[ok].min(), L[ok].max()))

# gma 的 day_light_hours 作逐月平均
drows = list(csv.DictReader(open(os.path.join(DATA, 'daily_ERA5_1991-2020.csv'),
                                  newline='', encoding='utf-8')))
days = np.arange(1, 366)
dl = np.asarray(climet.astronomy.day_light_hours(days, lat)).ravel()
mnum = np.array([int(r['date'][5:7]) for r in rows])
L_gma = np.array([dl[mnum == m].mean() for m in range(1, 13)])
print('  gma day_light_hours 的各月均值 (1..12):', np.round(L_gma, 3))
a57 = 6.75e-7 * I ** 3 - 7.71e-5 * I ** 2 + 1.792e-2 * I + 0.49239
a48 = 6.75e-7 * I ** 3.27 + 0.76
for lbl, a in (('a48', a48), ('a57', a57)):
    est = 16.0 * ((10.0 * Tm) / I[:, None]) ** a[:, None] * (L_gma[None, :] / 12.0) * (N / 30.0)
    r = P / est
    m = (P > 0) & np.isfinite(r)
    print('  %s + L=day_light_hours : 比值 min %.4f max %.4f mean %.4f'
          % (lbl, r[m].min(), r[m].max(), r[m].mean()))

print(SEP); print('B. MannKendall：UFk / UBk 反推'); print(SEP)
mk = climet.diagnosis.MannKendall(pr, axis=0)
UF = np.asarray(mk.UFk).ravel()
UB = np.asarray(mk.UBk).ravel()
n = len(pr)
print('  gma UFk[:5] =', np.round(UF[:5], 6))
print('  gma UBk[:5] =', np.round(UB[:5], 6))
print('  gma UFk[-1] = %.6f   UBk[-1] = %.6f' % (UF[-1], UB[-1]))

# 经典 MK 正向序列：s_k = sum_{i=1}^{k} sum_{j=k+1}^{n} sgn(x_j - x_i)
sk = np.array([np.sum(np.sign(pr[k:] - pr[:k])) for k in range(n)], float)
sk_rev = np.array([np.sum(np.sign(pr[:k] - pr[k:])) for k in range(n)], float)
print('  手算 sk[:5]      =', np.round(sk[:5], 6))
print('  手算 sk_rev[:5]  =', np.round(sk_rev[:5], 6))
kk = np.arange(1, n + 1, dtype=float)
E_k = kk * (kk + 1) / 4.0
V_k = kk * (kk - 1) * (4 * kk + 5) / 18.0
cands = {
    '(sk - E)/sqrt(V)': (sk - E_k) / np.sqrt(V_k),
    '(sk - E)/sqrt(V), E=k(k+1)/4, V=k(k-1)(4k+5)/18': (sk - E_k) / np.sqrt(V_k),
    'sk/sqrt(V)': sk / np.sqrt(V_k),
    '(sk-1)/sqrt(V)': (sk - 1) / np.sqrt(V_k),
    '(sk - E)/sqrt(V_all)': (sk - E_k) / np.sqrt(n * (n - 1) * (2 * n + 5) / 18.0),
}
for lbl, v in cands.items():
    print('  %-52s [:5]=%s 末=%.6f' % (lbl, np.round(v[:5], 5), v[-1]))
# 线性反推 UF 与 sk 的关系
A = np.column_stack([sk, np.ones(n)])
c, *_ = np.linalg.lstsq(A, UF, rcond=None)
print('  UF ≈ %.10f * sk + %.10f  残差 %.2e' % (c[0], c[1], np.abs(A @ c - UF).max()))
A2 = np.column_stack([sk_rev, np.ones(n)])
c2, *_ = np.linalg.lstsq(A2, UB, rcond=None)
print('  UB ≈ %.10f * sk_rev + %.10f  残差 %.2e' % (c2[0], c2[1], np.abs(A2 @ c2 - UB).max()))
print('  1/%.10f = %.6f ; sqrt(n(n-1)(2n+5)/18) = %.6f'
      % (c[0], 1 / c[0], np.sqrt(n * (n - 1) * (2 * n + 5) / 18.0)))
print('  1/%.10f = %.6f' % (c2[0], 1 / c2[0]))

print(SEP); print('C. SWAP：权重与 NaN 前缀'); print(SEP)
print('  SWAP(pre, a=0.9, n=44, scale=1, periodicity=365, ...)')
sw = np.asarray(climet.index.SWAP(pr, axis=0, periodicity=12)).ravel()
print('  月尺度 periodicity=12: len %d, NaN %d' % (len(sw), np.isnan(sw).sum()))
dpr = np.array([float(r['pr']) for r in drows])
swd = np.asarray(climet.index.SWAP(dpr, axis=0)).ravel()
print('  日尺度: len %d, NaN %d (前 %d)' % (len(swd), np.isnan(swd).sum(), np.isnan(swd).sum()))
print('  有效段 mean %.4f std %.4f' % (np.nanmean(swd), np.nanstd(swd)))
# 脉冲反推权重
for L in (500, 800):
    p2 = np.zeros(L); p2[300] = 100.0
    o = np.asarray(climet.index.SWAP(p2, axis=0)).ravel()
    v = o[~np.isnan(o)]
    if len(v) == 0:
        print('  脉冲 L=%d 全 NaN' % L); continue
    print('  脉冲 L=%d: 输出前若干(相对最大) %s'
          % (L, np.round(o[300:308] / np.abs(o[300:308]).max(), 6)))
    print('           归一化权重 %s' % np.round(np.abs(o[300:307]) / np.abs(o[300]), 6))
