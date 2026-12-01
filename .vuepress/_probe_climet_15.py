# -*- coding: utf-8 -*-
"""探针15：解出 Buishand 'LL Ration' 与 'U' 的确切表达式。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import math

np.set_printoptions(precision=8, suppress=True)

CASES = {
    'ramp6': np.arange(1., 7.),
    'shift6': np.array([1., 2., 3., 4., 5., 10.]),
    'step8': np.array([1., 1., 1., 1., 5., 5., 5., 5.]),
    'noisy6': np.array([2., 4., 3., 5., 9., 6.]),
    'seq12': np.arange(1., 13.),
    'flat8': np.full(8, 5.0),
}
for name, x in CASES.items():
    ll = climet.diagnosis.Buishand(x, axis=0, method='LL Ration')
    u = climet.diagnosis.Buishand(x, axis=0, method='U')
    n = len(x); xb = x.mean()
    S = np.cumsum(x - xb)
    k = np.arange(1, n + 1)
    ss = np.sum((x - xb) ** 2)
    sig = math.sqrt(ss)
    print(f'--- {name} n={n} xb={xb:.4f} sqrt(SS)={sig:.6f}')
    print(f'    gma LL={getattr(ll, ll._fields[0]):.10f} loc={ll.loc}   '
          f'gma U={getattr(u, u._fields[0]):.10f} loc={u.loc}')
    print(f'    S={S}')
    # LL 候选分母
    for kk in range(1, n):
        pass
    cands = {
        '|S_k|/k/sqrt(SS/n)': np.max(np.abs(S) / k / (sig / math.sqrt(n))),
        '|S_k|/k^2/(sig/sqrt(n))': np.max(np.abs(S) / k ** 2 / (sig / math.sqrt(n))),
        '|S_k|/k/sig': np.max(np.abs(S) / k / sig),
        '|S_k|/k^2/sig': np.max(np.abs(S) / k ** 2 / sig),
        '|S_k|/k^2 * n/sig': np.max(np.abs(S) / k ** 2 * n / sig),
        '|S_k|/(k*sqrt(SS))': np.max(np.abs(S) / (k * sig)),
        '|S_k|/(k^2*sqrt(SS))': np.max(np.abs(S) / (k ** 2 * sig)),
        '|S_k|/k * n/(n-1)/sig': np.max(np.abs(S) / k * n / (n - 1) / sig),
    }
    for cn, cv in cands.items():
        print(f'      LL cand {cn:26s} = {cv:.10f}')
    # U 候选
    ucands = {
        'max|(n-2k)S/(k(n-k))/sig|': np.max(np.abs((n - 2 * k) * S / (k * (n - k))) / sig),
        'max|(n-2k)S/(k(n-k))*n/sig|': np.max(np.abs((n - 2 * k) * S / (k * (n - k))) * n / sig),
        'max|(n-2k)S/k/sig|': np.max(np.abs((n - 2 * k) * S / k) / sig),
        'max|(n-2k)S/(k*n)|': np.max(np.abs((n - 2 * k) * S / (k * n))),
        'max|(n-2k)S/(k(n-k))|*sqrt(SS)/n': np.max(np.abs((n - 2 * k) * S / (k * (n - k)))) * sig / n,
        'max|(n-2k)S/(k^2)|/sig': np.max(np.abs((n - 2 * k) * S / k ** 2) / sig),
    }
    for cn, cv in ucands.items():
        print(f'      U  cand {cn:26s} = {cv:.10f}')
