# -*- coding: utf-8 -*-
"""第四阶段：Buishand LL Ration / U 的公式穷举识别。"""
import sys, os
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import csv

SEP = '=' * 78
with open(r'D:\github\gma\.vuepress\public\data\monthly_ERA5_1991-2020.csv',
          newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
rng = np.random.default_rng(2024)
cases = {
    'step': np.concatenate([np.full(100, 10.0), np.full(100, 20.0)]),
    'trend': np.arange(200) * 1.0 + 50,
    'rw': np.cumsum(rng.normal(0, 1, 150)),
    'normal': rng.normal(10, 3, 200),
    'era5': np.array([float(r['pr']) for r in rows]),
}
tg = {}
for nm, a in cases.items():
    r1 = climet.diagnosis.Buishand(a, axis=0, method='LL Ration')
    r2 = climet.diagnosis.Buishand(a, axis=0, method='U')
    tg[nm] = (getattr(r1, r1._fields[0]), getattr(r2, r2._fields[0]),
              r1.loc, r2.loc)
    print('  %-7s LL=%.10f(loc=%d)  U=%.10f(loc=%d)' % (nm, tg[nm][0], tg[nm][2],
                                                        tg[nm][1], tg[nm][3]))


def prep(a):
    a = np.asarray(a, float)
    n = len(a)
    xb = a.mean()
    S = np.concatenate([[0.0], np.cumsum(a - xb)])
    Sk = S[1:]                              # S_1..S_n
    SS = np.sqrt(((a - xb) ** 2).sum())     # sqrt(sum dev^2)
    sd0 = SS / np.sqrt(n)                   # 总体标准差
    sd1 = np.sqrt(((a - xb) ** 2).sum() / (n - 1))
    k = np.arange(1, n + 1)
    return a, n, xb, Sk, SS, sd0, sd1, k


print(SEP); print('B1. LL：假设 LL = max|S_k| / (k* · σ)，k* = argmax|S_k|'); print(SEP)
for nm, a in cases.items():
    a, n, xb, Sk, SS, sd0, sd1, k = prep(a)
    i = int(np.argmax(np.abs(Sk)))
    print('  %-7s LL_gma=%.10f  假设式=%.10f (k*=%d)  d=%.2e'
          % (nm, tg[nm][0], np.abs(Sk[i]) / ((i + 1) * sd0), i + 1,
             abs(tg[nm][0] - np.abs(Sk[i]) / ((i + 1) * sd0))))

print(SEP); print('B2. LL：max_k |S_k| / (k·σ) 的真正 max'); print(SEP)
for nm, a in cases.items():
    a, n, xb, Sk, SS, sd0, sd1, k = prep(a)
    print('  %-7s LL_gma=%.10f  max_k|S_k|/(k·sd0)=%.10f'
          % (nm, tg[nm][0], (np.abs(Sk) / (k * sd0)).max()))

print(SEP); print('B3. U：穷举候选（要求 5 案例全对）'); print(SEP)


def u_candidates(a):
    a, n, xb, Sk, SS, sd0, sd1, k = prep(a)
    n1 = n - 1
    kn = np.arange(1, n1 + 1)          # 1..n-1
    Sn = Sk[:n1]
    out = {}
    out['max|(n-2k)S_k/(k(n-k))|'] = np.abs((n - 2 * kn) * Sn / (kn * (n - kn))).max()
    out['max|(n-2k)S_k/(k(n-k))|/sqrt(n)'] = out['max|(n-2k)S_k/(k(n-k))|'] / np.sqrt(n)
    out['max|(n-2k)S_k/(k(n-k))|/sd0'] = out['max|(n-2k)S_k/(k(n-k))|'] / sd0
    out['max|(n-2k)S_k/(k(n-k))|/SS'] = out['max|(n-2k)S_k/(k(n-k))|'] / SS
    out['max|(n-2k)S_k/(k(n-k))*sqrt(n)'] = out['max|(n-2k)S_k/(k(n-k))|'] * np.sqrt(n)
    out['max|S_k|*|n-2k|/(k(n-k))'] = (np.abs(Sn) * np.abs(n - 2 * kn) / (kn * (n - kn))).max()
    out['max|S_k|*|n-2k|/(k(n-k))/sqrt(n)'] = out['max|S_k|*|n-2k|/(k(n-k))'] / np.sqrt(n)
    out['max|S_k|*|n-2k|/(k(n-k))/sd0'] = out['max|S_k|*|n-2k|/(k(n-k))'] / sd0
    out['max|S_k|*|n-2k|/(k(n-k))/SS'] = out['max|S_k|*|n-2k|/(k(n-k))'] / SS
    out['max|S_k|*|n-2k|/(k*n)/sd0'] = (np.abs(Sn) * np.abs(n - 2 * kn) / (kn * n) / sd0).max()
    out['max|S_k|*|n-2k|/(k*n)'] = (np.abs(Sn) * np.abs(n - 2 * kn) / (kn * n)).max()
    # 归一化部分和版本
    Sstar = Sn / sd0
    out['max|(n-2k)S*_k/(k(n-k))|'] = np.abs((n - 2 * kn) * Sstar / (kn * (n - kn))).max()
    out['max|(n-2k)S*_k/(k(n-k))|/sqrt(n)'] = out['max|(n-2k)S*_k/(k(n-k))|'] / np.sqrt(n)
    # Pettitt 型
    out['max|(n-2k)S_k/k|'] = (np.abs((n - 2 * kn) * Sn / kn)).max()
    out['max|(n-2k)S_k/k|/sqrt(n)'] = out['max|(n-2k)S_k/k|'] / np.sqrt(n)
    out['max|S_k|/k*|n-2k|/n'] = (np.abs(Sn) / kn * np.abs(n - 2 * kn) / n).max()
    return out


for nm, a in cases.items():
    c = u_candidates(a)
    best = sorted(c.items(), key=lambda kv: abs(kv[1] - tg[nm][1]))[:4]
    print('  %-7s U_gma=%.10f   最接近: %s' % (nm, tg[nm][1],
          ' | '.join('%s=%.8f(d=%.1e)' % (k, v, abs(v - tg[nm][1])) for k, v in best)))

print(SEP); print('B4. U：直接反推 —— U_gma * 某些量 是什么？'); print(SEP)
for nm, a in cases.items():
    a, n, xb, Sk, SS, sd0, sd1, k = prep(a)
    n1 = n - 1
    kn = np.arange(1, n1 + 1)
    Sn = Sk[:n1]
    U = tg[nm][1]
    core = np.abs((n - 2 * kn) * Sn / (kn * (n - kn)))
    print('  %-7s U=%.8f | max|core|=%.8f | U/core=%.6f | U*sqrt(n)=%.6f | U*sd0=%.6f | U*n=%.6f'
          % (nm, U, core.max(), U / core.max(), U * np.sqrt(n), U * sd0, U * n))
    # 尝试：U = max_k |S_k|·|n-2k| / (k(n-k)) / sqrt(n) 的另一分母变体
    for lbl, val in (('core*k', None),):
        pass
    # 用 argmax 位置反推
    j = int(np.argmax(core))
    print('        core argmax k=%d  该处 |S_k|=%.6f  core=%.6f' % (j + 1, abs(Sn[j]), core[j]))

print(SEP); print('B5. LL：穷举'); print(SEP)


def ll_candidates(a):
    a, n, xb, Sk, SS, sd0, sd1, k = prep(a)
    n1 = n - 1
    kn = np.arange(1, n1 + 1)
    Sn = Sk[:n1]
    out = {}
    i = int(np.argmax(np.abs(Sk)))
    out['max|S_k|/(argmax_k * sd0)'] = np.abs(Sk[i]) / ((i + 1) * sd0)
    out['max|S_k|/(argmax_k * SS/np.sqrt(n))'] = np.abs(Sk[i]) / ((i + 1) * sd0)
    out['2*max|S_k|/(sqrt(n)*SS)'] = 2 * np.abs(Sk).max() / (np.sqrt(n) * SS)
    out['max|S_k|/(sqrt(n)*sd0*argmax_k/np.sqrt(n))'] = np.abs(Sk[i]) / ((i + 1) * sd0)
    out['max_k|S_k|/(k*sd0)'] = (np.abs(Sk) / (k * sd0)).max()
    out['max_k|S_k|/(k*SS/sqrt(n))'] = out['max_k|S_k|/(k*sd0)']
    out['max|S_k|/k/max|S_k|'] = np.abs(Sk).max() / np.arange(1, n + 1).min()
    out['max|S_k|/(sqrt(SS)*sqrt(n)/2)'] = np.abs(Sk).max() / (SS * np.sqrt(n) / 2)
    out['max|S_k|/((n/2)*sd0)'] = np.abs(Sk).max() / ((n / 2) * sd0)
    out['max|S_k|/(sqrt(n)*sd0)'] = np.abs(Sk).max() / (np.sqrt(n) * sd0)
    out['max|S_k|/SS'] = np.abs(Sk).max() / SS
    out['max|S_k|/sqrt(n)'] = np.abs(Sk).max() / np.sqrt(n)
    out['max|S_k|/(n/2)'] = np.abs(Sk).max() / (n / 2)
    return out


for nm, a in cases.items():
    c = ll_candidates(a)
    best = sorted(c.items(), key=lambda kv: abs(kv[1] - tg[nm][0]))[:4]
    print('  %-7s LL_gma=%.10f   最接近: %s' % (nm, tg[nm][0],
          ' | '.join('%s=%.8f(d=%.1e)' % (k, v, abs(v - tg[nm][0])) for k, v in best)))
