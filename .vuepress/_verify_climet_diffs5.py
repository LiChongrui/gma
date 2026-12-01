# -*- coding: utf-8 -*-
"""第五阶段：钉死 Buishand 四个统计量的精确公式 + 其余实现核对汇总。"""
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
    o = {}
    for m in ('Q', 'Range', 'LL Ration', 'U'):
        r = climet.diagnosis.Buishand(a, axis=0, method=m)
        o[m] = (getattr(r, r._fields[0]), r.loc)
    tg[nm] = o
    print('  %-7s Q=%.10f R=%.10f LL=%.10f U=%.10f  (loc: %d/%d/%d/%d)'
          % (nm, o['Q'][0], o['Range'][0], o['LL Ration'][0], o['U'][0],
             o['Q'][1], o['Range'][1], o['LL Ration'][1], o['U'][1]))

print(SEP); print('1. U：验证 U = [Σ_{k=1}^{n-1} S_k^2 / σ^2] / (n(n+1))'); print(SEP)
for nm, a in cases.items():
    a = np.asarray(a, float); n = len(a); xb = a.mean()
    S = np.concatenate([[0.0], np.cumsum(a - xb)])
    ss = np.sqrt(((a - xb) ** 2).sum())
    sig = ss / np.sqrt(n)                       # 总体标准差
    U_c = (np.sum(S[1:n] ** 2) / sig ** 2) / (n * (n + 1))
    print('  %-7s U_gma=%.10f  U_lit=%.10f  d=%.2e'
          % (nm, tg[nm]['U'][0], U_c, abs(tg[nm]['U'][0] - U_c)))

print(SEP); print('2. Q / Range：验证 gma 形式 == 文献 σ-归一化形式'); print(SEP)
for nm, a in cases.items():
    a = np.asarray(a, float); n = len(a); xb = a.mean()
    S = np.concatenate([[0.0], np.cumsum(a - xb)])
    ss = np.sqrt(((a - xb) ** 2).sum())
    sig = ss / np.sqrt(n)
    # 文献 (pyHomogeneity/WMO)：S(k)=Σ(xi-x̄)/σ，再除以 √n
    Q_lit = (np.abs(S[1:]).max() / sig) / np.sqrt(n)
    R_lit = ((S[1:].max() - S[1:].min()) / sig) / np.sqrt(n)
    Q_alt = (np.abs(S[1:]).max() / sig) / np.sqrt(n)   # 同上
    print('  %-7s Q_gma=%.10f  Q_lit=%.10f d=%.1e | R_gma=%.10f  R_lit=%.10f d=%.1e'
          % (nm, tg[nm]['Q'][0], Q_lit, abs(tg[nm]['Q'][0] - Q_lit),
             tg[nm]['Range'][0], R_lit, abs(tg[nm]['Range'][0] - R_lit)))

print(SEP); print('3. LL Ration：候选穷举（要求 5 案例全对）'); print(SEP)


def ll_cands(a):
    a = np.asarray(a, float); n = len(a); xb = a.mean()
    S = np.concatenate([[0.0], np.cumsum(a - xb)])
    ss = np.sqrt(((a - xb) ** 2).sum())
    sig0 = ss / np.sqrt(n)               # 总体标准差
    sig1 = np.sqrt(((a - xb) ** 2).sum() / (n - 1))
    k = np.arange(1, n)                  # 1..n-1
    Sn = S[1:n]
    out = {}
    # Worsley 型 V（σ 归一化）
    v = np.abs(Sn) / np.sqrt(k * (n - k))
    out['max|S_k|/sqrt(k(n-k))/sd0'] = v.max() / sig0
    out['max|S_k|/sqrt(k(n-k))/sd1'] = v.max() / sig1
    out['max|S_k|/sqrt(k(n-k))'] = v.max()
    out['max|S_k|/sqrt(k(n-k))/ss'] = v.max() / ss
    out['max|S_k|/sqrt(k(n-k))/sqrt(n)'] = v.max() / np.sqrt(n)
    # 归一化部分和后再除 √n
    out['max|S_k|/k/sd0'] = (np.abs(Sn) / k / sig0).max()
    out['max|S_k|/k/sd1'] = (np.abs(Sn) / k / sig1).max()
    out['max|S_k|/k'] = (np.abs(Sn) / k).max()
    out['max|S_k|/k/sqrt(n)'] = (np.abs(Sn) / k / np.sqrt(n)).max()
    # V 归一化后再乘 √n
    out['max|S_k|/sqrt(k(n-k))*sqrt(n)/sd0'] = v.max() * np.sqrt(n) / sig0
    out['max|S_k|/sqrt(k(n-k))*sqrt(n)/ss'] = v.max() * np.sqrt(n) / ss
    # Worsley W
    out['Worsley W = sqrt(n-2V)/sqrt(1-V^2/n)'] = (
        np.sqrt(n - 2 * v.max() / sig0) / np.sqrt(1 - (v.max() / sig0) ** 2 / n))
    # 比值型
    out['Q/R'] = None
    return out


for nm, a in cases.items():
    c = ll_cands(a)
    c.pop('Q/R')
    tgt = tg[nm]['LL Ration'][0]
    best = sorted(c.items(), key=lambda kv: abs(kv[1] - tgt))[:3]
    print('  %-7s LL_gma=%.10f   最接近: %s' % (nm, tgt,
          ' | '.join('%s=%.10f(d=%.1e)' % (k, v, abs(v - tgt)) for k, v in best)))

print(SEP); print('4. LL Ration：用 spike 序列做解析诊断'); print(SEP)
for n in (10, 20, 50):
    a = np.zeros(n); a[-1] = 1.0            # 末点脉冲
    r = climet.diagnosis.Buishand(a, axis=0, method='LL Ration')
    LL = getattr(r, r._fields[0])
    xb = a.mean()
    S = np.concatenate([[0.0], np.cumsum(a - xb)])
    ss = np.sqrt(((a - xb) ** 2).sum()); sig0 = ss / np.sqrt(n)
    k = np.arange(1, n)
    print('  n=%d spike-end: LL=%.10f | S_k=%.6f (k=1..n-1) | max|S|/sqrt(k(n-k))/sd0=%.10f'
          % (n, LL, S[1], (np.abs(S[1:]) / np.sqrt(k * (n - k))).max() / sig0))
    print('        S_k 前几个:', np.round(S[1:5], 6), ' 末几个:', np.round(S[-3:], 6))

print(SEP); print('5. LL Ration：逐 k 值域（对 trend，解析可算）'); print(SEP)
a = cases['trend'].astype(float); n = len(a); xb = a.mean()
S = np.concatenate([[0.0], np.cumsum(a - xb)])
ss = np.sqrt(((a - xb) ** 2).sum()); sig0 = ss / np.sqrt(n)
k = np.arange(1, n)
f = np.abs(S[1:]) / np.sqrt(k * (n - k))
i = int(np.argmax(f))
print('  trend: argmax k=%d  |S_k|=%.6f  sqrt(k(n-k))=%.6f  ratio=%.6f  /sd0=%.10f'
      % (i + 1, abs(S[i + 1]), np.sqrt((i + 1) * (n - i - 1)), f[i], f[i] / sig0))
print('  gma LL = %.10f' % tg['trend']['LL Ration'][0])
for cand, lbl in ((f[i] / sig0, 'fmax/sd0'),
                   (f[i] / (ss / np.sqrt(n)), 'fmax/sd0 again'),
                   (f[i] / ss * np.sqrt(n), 'fmax/ss*sqrt(n)'),
                   (f[i] / ss, 'fmax/ss'),
                   (f[i] / np.sqrt(n), 'fmax/sqrt(n)'),
                   (f[i], 'fmax')):
    print('     %-22s = %.10f  d=%.2e' % (lbl, cand, abs(cand - tg['trend']['LL Ration'][0])))
