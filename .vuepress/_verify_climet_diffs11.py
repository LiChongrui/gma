# -*- coding: utf-8 -*-
"""第十一阶段：Thornthwaite 昼长取法 + MannKendall UF/UB + SWAP。"""
import sys, os, csv
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np

SEP = '=' * 78
DATA = r'D:\github\gma\.vuepress\public\data'
rows = list(csv.DictReader(open(os.path.join(DATA, 'monthly_ERA5_1991-2020.csv'),
                                newline='', encoding='utf-8')))
drows = list(csv.DictReader(open(os.path.join(DATA, 'daily_ERA5_1991-2020.csv'),
                                  newline='', encoding='utf-8')))
pr = np.array([float(r['pr']) for r in rows])
tm = np.array([float(r['tmean']) for r in rows])
lat = 43.8256

print(SEP); print('A. Thornthwaite：L 的取法'); print(SEP)
days = np.arange(1, 366)
dl = np.asarray(climet.astronomy.day_light_hours(days, lat)).ravel()
doy = np.array([int(r['date'][8:10]) for r in drows])
dmm = np.array([int(r['date'][5:7]) for r in drows])
dyr = np.array([int(r['date'][:4]) for r in drows])
yr = np.array([int(r['date'][:4]) for r in rows])
mm = np.array([int(r['date'][5:7]) for r in rows])

pet = np.asarray(climet.et0.Thornthwaite(tm, lat=lat, axis=0,
                                          start_year=1991, start_month=1)).ravel()
P = pet.reshape(30, 12)
Tm = np.maximum(tm.reshape(30, 12), 0.0)
# 真实天数（含闰年）
Nreal = np.zeros((30, 12), float)
for i in range(30):
    for j in range(12):
        Nreal[i, j] = int(((dyr == yr[i]) & (dmm == j + 1)).sum())
I = np.sum((Tm / 5.0) ** 1.514, axis=1)
a = 6.75e-7 * I ** 3 - 7.71e-5 * I ** 2 + 1.792e-2 * I + 0.49239

cands = {}
# 逐月平均昼长
Lm_avg = np.zeros((30, 12))
Lm_mid = np.zeros((30, 12))
Lm_first = np.zeros((30, 12))
doy_first = np.array([1, 32, 60, 91, 121, 152, 182, 213, 244, 274, 305, 335])
doy_mid = np.array([15, 46, 74, 105, 135, 166, 196, 227, 258, 288, 319, 349])
for i in range(30):
    for j in range(12):
        sel = (dyr == yr[i]) & (dmm == j + 1)
        Lm_avg[i, j] = dl[doy[sel] - 1].mean() if sel.any() else 12.0
    Lm_mid[i, :] = dl[doy_mid - 1]
    Lm_first[i, :] = dl[doy_first - 1]
cands['月平均昼长'] = Lm_avg
cands['月中昼长'] = Lm_mid
cands['月初昼长'] = Lm_first
cands['固定 L=12'] = np.full((30, 12), 12.0)

for lbl, Lm in cands.items():
    for Nlbl, Nm in (('真实天数', Nreal), ('固定30天', np.full((30, 12), 30.0))):
        est = 16.0 * ((10.0 * Tm) / I[:, None]) ** a[:, None] * (Lm / 12.0) * (Nm / 30.0)
        r = P / est
        m = (P > 0) & np.isfinite(r)
        print('  L=%-8s N=%-8s : 比值 min %.6f max %.6f mean %.6f'
              % (lbl, Nlbl, r[m].min(), r[m].max(), r[m].mean()))

print(SEP); print('B. MannKendall：UFk / UBk 反推'); print(SEP)
mk = climet.diagnosis.MannKendall(pr, axis=0)
UF = np.asarray(mk.UFk).ravel()
UB = np.asarray(mk.UBk).ravel()
n = len(pr)
print('  gma UFk[:5] =', np.round(UF[:5], 6))
print('  gma UBk[:5] =', np.round(UB[:5], 6))
sk = np.array([np.sum(np.sign(pr[k:] - pr[:k])) for k in range(n)], float)
skr = np.array([np.sum(np.sign(pr[:k] - pr[k:])) for k in range(n)], float)
kk = np.arange(1, n + 1, dtype=float)
E1 = kk * (kk - 1) * (4 * kk + 5) / 18.0
V1 = kk * (kk - 1) * (2 * kk + 5) / 18.0
E2 = kk * (kk + 1) / 4.0
tests = {
    '(sk-E1)/sqrt(V1)': (sk - E1) / np.sqrt(V1),
    '(sk-E2)/sqrt(V1)': (sk - E2) / np.sqrt(V1),
    'sk/sqrt(V1)': sk / np.sqrt(V1),
    '(sk-1)/sqrt(V1)': (sk - 1) / np.sqrt(V1),
    '(sk-E1)/sqrt(V1_all)': (sk - E1) / np.sqrt(n * (n - 1) * (2 * n + 5) / 18.0),
    '(sk-E1)/sqrt(V1), E1=k(k-1)(4k+5)/18': (sk - E1) / np.sqrt(V1),
}
for lbl, v in tests.items():
    print('  %-34s [:5]=%s 末=%.6f' % (lbl, np.round(v[:5], 5), v[-1]))
print('  gma UFk 末 = %.6f' % UF[-1])
# 反向
tests2 = {
    '(skr-E1)/sqrt(V1)': (skr - E1) / np.sqrt(V1),
    '(skr-E2)/sqrt(V1)': (skr - E2) / np.sqrt(V1),
    'skr/sqrt(V1)': skr / np.sqrt(V1),
}
for lbl, v in tests2.items():
    print('  %-34s [:5]=%s 末=%.6f' % (lbl, np.round(v[:5], 5), v[-1]))
print('  gma UBk 末 = %.6f' % UB[-1])

print(SEP); print('C. SWAP'); print(SEP)
prd = np.array([float(r['pr']) for r in drows])
sw = np.asarray(climet.index.SWAP(prd, axis=0)).ravel()
print('  日尺度: len %d, NaN %d' % (len(sw), np.isnan(sw).sum()))
if np.isnan(sw).sum() < len(sw):
    print('  有效段 mean %.4f std %.4f' % (np.nanmean(sw), np.nanstd(sw)))
# 脉冲反推权重
p2 = np.zeros(800); p2[400] = 100.0
o = np.asarray(climet.index.SWAP(p2, axis=0)).ravel()
print('  脉冲输出 NaN 数 %d' % np.isnan(o).sum())
w = np.abs(o[400:445])
w = w / w.max()
print('  归一化权重 w0..w10:', np.round(w[:11], 6))
print('  相邻比 w[i]/w[i-1]:', np.round(w[1:11] / w[:10], 6))
print('  0.9^i            :', np.round([0.9 ** i for i in range(10)], 6))
print('  权重和(前44) %.6f' % w[:44].sum())
