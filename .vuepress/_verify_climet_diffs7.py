# -*- coding: utf-8 -*-
"""第七阶段：Thornthwaite / MannKendall / SWAP 的精确公式反推。"""
import sys, os, csv
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np

SEP = '=' * 78
DATA = r'D:\github\gma\.vuepress\public\data'
with open(os.path.join(DATA, 'monthly_ERA5_1991-2020.csv'), newline='', encoding='utf-8') as f:
    mrows = list(csv.DictReader(f))
pr = np.array([float(r['pr']) for r in mrows])
dates = [r['date'] for r in mrows]
drows = list(csv.DictReader(open(os.path.join(DATA, 'daily_ERA5_1991-2020.csv'), newline='', encoding='utf-8')))
tm_mon = np.array([float(r['tmean']) for r in mrows])
lat = 43.8256

print(SEP); print('A. Thornthwaite：逐年 I，a 的两种版本，昼长 L'); print(SEP)
pet = np.asarray(climet.et0.Thornthwaite(tm_mon, lat=lat, axis=0,
                                          start_year=1991, start_month=1)).ravel()
P = pet.reshape(30, 12)
Tm = np.maximum(tm_mon.reshape(30, 12), 0.0)
N = np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], float)
N = np.tile(N, (30, 1))
I_year = np.sum((Tm / 5.0) ** 1.514, axis=1)
print('  逐年 I: min %.3f max %.3f' % (I_year.min(), I_year.max()))

a1948 = (6.75e-7) * I_year ** 3.27 + 0.76
a1957 = (6.75e-7 * I_year ** 3 - 7.71e-5 * I_year ** 2
         + 1.792e-2 * I_year + 0.49239)
for lbl, a in (('a = 6.75e-7 I^3.27 + 0.76 (Thornthwaite 1948)', a1948),
               ('a = 6.75e-7 I^3 - 7.71e-5 I^2 + 1.792e-2 I + 0.49239 (1957)', a1957)):
    for Llbl, L in (('L=12', np.full((30, 12), 12.0)),):
        est = 16.0 * ((10.0 * Tm) / I_year[:, None]) ** a[:, None] * (L / 12.0) * (N / 30.0)
        r = P / est
        print('  %-52s %s : 比值 min %.4f max %.4f mean %.4f'
              % (lbl, Llbl, r.min(), r.max(), r.mean()))

# 用 gma 的 day_light_hours 构造逐月平均昼长
days = np.arange(1, 366)
dl = np.asarray(climet.astronomy.day_light_hours(days, lat)).ravel()
doy = np.array([int(r['date'][8:10]) for r in drows])
ym = np.array([int(r['date'][:4]) for r in mrows])
Lmon = np.array([dl[doy[i] - 1] for i in range(len(doy))]).reshape(30, 12)
a1957 = (6.75e-7 * I_year ** 3 - 7.71e-5 * I_year ** 2
         + 1.792e-2 * I_year + 0.49239)
est = 16.0 * ((10.0 * Tm) / I_year[:, None]) ** a1957[:, None] * (Lmon / 12.0) * (N / 30.0)
r = P / est
print('  1957 版 a + 真实逐月昼长 L: 比值 min %.4f max %.4f mean %.4f' % (r.min(), r.max(), r.mean()))
print('  逐年比值（首末）:', np.round(r.mean(axis=1)[:3], 4), np.round(r.mean(axis=1)[-3:], 4))

print(SEP); print('B. MannKendall：UFk / UBk 反推'); print(SEP)
mk = climet.diagnosis.MannKendall(pr, axis=0)
UF = np.asarray(mk.UFk).ravel()
UB = np.asarray(mk.UBk).ravel()
n = len(pr)
S_all = 0
sk = []
for i in range(n):
    S_all += np.sum(np.sign(pr[i + 1:] - pr[i]))
    sk.append(S_all)
sk = np.array(sk, float)
print('  gma UFk[:4] =', np.round(UF[:4], 6))
print('  手算 S_k[:4] =', sk[:4])
# 候选： (S_k - E_k)/sqrt(Var_k)
E_k = k = None
kk = np.arange(1, n + 1)
E_k = kk * (kk - 1) * (4 * kk + 5) / 18.0
V_k = kk * (kk - 1) * (2 * kk + 5) / 18.0
for lbl, val in (('(S_k - E_k)/sqrt(V_k)', (sk - E_k) / np.sqrt(V_k)),
                 ('(S_k - E_k)/sqrt(V_k) with E=k(k-1)(4k+1)/6',
                  (sk - kk * (kk - 1) * (4 * kk + 1) / 6.0) / np.sqrt(V_k))):
    print('  %-46s [:4]=%s  末端=%.6f' % (lbl, np.round(val[:4], 6), val[-1]))
print('  gma UFk 末端 = %.6f' % UF[-1])
# 变体：Var 用全序列 Var(S)
varS = n * (n - 1) * (2 * n + 5) / 18.0
print('  S_k/sqrt(Var(S_all)) 末端 = %.6f' % (sk[-1] / np.sqrt(varS)))
print('  (S_k-1)/sqrt(Var(S_all)) 末端 = %.6f' % ((sk[-1] - 1) / np.sqrt(varS)))
# 逐点拟合：UF_k = a*sk + b ?
A = np.column_stack([sk, np.ones(n)])
coef, *_ = np.linalg.lstsq(A, UF, rcond=None)
print('  线性拟合 UF_k = %.8f * S_k + %.8f ; 残差 %.2e' % (coef[0], coef[1], np.abs(A @ coef - UF).max()))
print('  1/%.8f = %.6f  (即 sqrt(Var)=%.4f)' % (coef[0], 1 / coef[0], 1 / coef[0]))
print('  sqrt(n(n-1)(2n+5)/18) = %.6f' % np.sqrt(varS))
# UB
sk_rev = np.cumsum([np.sum(np.sign(pr[i] - pr[:i])) for i in range(n)])
A2 = np.column_stack([sk_rev, np.ones(n)])
c2, *_ = np.linalg.lstsq(A2, UB, rcond=None)
print('  线性拟合 UB_k = %.8f * S_rev + %.8f ; 残差 %.2e' % (c2[0], c2[1], np.abs(A2 @ c2 - UB).max()))
print('  gma UBk[:4] =', np.round(UB[:4], 6), ' 手算 S_rev[:4] =', np.round(sk_rev[:4], 6))
print('  gma UBk[-1] = %.6f' % UB[-1])

print(SEP); print('C. SWAP：权重与 NaN 前缀'); print(SEP)
d = np.genfromtxt(os.path.join(DATA, 'daily_ERA5_1991-2020.csv'),
                   delimiter=',', names=True, dtype=None, encoding='utf-8')
prd = d['pr']
sw = np.asarray(climet.index.SWAP(prd, axis=0)).ravel()
print('  长度 %d ; NaN 数 %d ; 前 %d 个 NaN' % (len(sw), np.isnan(sw).sum(), np.isnan(sw).sum()))
print('  有效段 mean %.4f std %.4f' % (np.nanmean(sw), np.nanstd(sw)))
# 反推权重：单脉冲实验
import copy
p2 = np.zeros(400); p2[100] = 100.0
sw2 = np.asarray(climet.index.SWAP(p2, axis=0)).ravel()
valid = sw2[~np.isnan(sw2)]
print('  单脉冲序列输出（相对首个非 NaN）:')
base = np.nanmax(np.abs(sw2))
print('   ', np.round(sw2[100:110] / base, 6))
print('   归一化权重（前 8）:', np.round(np.abs(sw2[100:108]) / np.abs(sw2[100]), 6))
print('   权重比 w1/w0 = %.6f (a=0.9 -> 0.9?)' % (abs(sw2[101]) / abs(sw2[100])))
print('   a=0.9 的理论: w0..w7 =', np.round([0.9 ** i for i in range(8)], 6))
