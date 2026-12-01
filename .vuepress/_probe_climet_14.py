# -*- coding: utf-8 -*-
"""探针14：自动化搜索 Buishand 统计量与 SNHT 的 T 的确切表达式。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import math
import itertools

np.set_printoptions(precision=8, suppress=True)

CASES = {
    'ramp6': np.arange(1., 7.),
    'shift6': np.array([1., 2., 3., 4., 5., 10.]),
    'step8': np.array([1., 1., 1., 1., 5., 5., 5., 5.]),
    'noisy6': np.array([2., 4., 3., 5., 9., 6.]),
    'seq12': np.arange(1., 13.),
}
GMA = {}
for name, x in CASES.items():
    GMA[name] = {}
    for m in ('Q', 'Range', 'LL Ration', 'U'):
        res = climet.diagnosis.Buishand(x, axis=0, method=m)
        GMA[name][m] = float(getattr(res, res._fields[0]))
    res = climet.diagnosis.SNHT(x, axis=0)
    GMA[name]['SNHT'] = float(res.MAXT)

# ---------- 构造候选 S 序列 ----------
def s_variants(x):
    n = len(x)
    xb = x.mean()
    k = np.arange(1, n + 1)
    S = np.cumsum(x - xb)
    Sadj = S - k * xb
    # 前后段均值形式
    out = {
        'S_cumsum_dev': S,
        'S_adjusted': Sadj,
        'S_cumsum_raw_centered': np.cumsum(x) - k * xb,
        'S_adjusted2': np.cumsum(x - xb) - k * (xb - xb),
    }
    return out

DENOMS = {
    'sqrt(n)': lambda n: math.sqrt(n),
    'n': lambda n: n,
    'n-1': lambda n: n - 1,
    'sqrt(n(n-1)(2n+5)/18)': lambda n: math.sqrt(n * (n - 1) * (2 * n + 5) / 18),
    'sqrt(n-1)': lambda n: math.sqrt(n - 1),
    'n^2': lambda n: n ** 2,
    'sqrt(n)*sqrt(n-1)': lambda n: math.sqrt(n * (n - 1)),
}

print('=== Buishand 候选公式搜索 ===')
hits = {}
for sname in ('S_cumsum_dev', 'S_adjusted', 'S_cumsum_raw_centered'):
    for dname, dfn in DENOMS.items():
        for agg, aggname in ((np.max, 'max'), (lambda v: v.max() - v.min(), 'range'),
                             (lambda v: np.max(np.abs(v)), 'maxabs')):
            for sq, sqname in ((1, 'linear'), (2, 'sqrt')):
                ok = True
                for cname, x in CASES.items():
                    S = s_variants(x)[sname]
                    val = agg(S) / dfn(len(x))
                    if sq == 2:
                        val = math.sqrt(abs(val))
                    if not np.isfinite(val):
                        ok = False
                        break
                    if abs(val - GMA[cname]['Q']) > 1e-6 * max(1.0, abs(GMA[cname]['Q'])):
                        ok = False
                        break
                if ok:
                    hits[(sname, dname, aggname, sqname)] = True
                    print('  MATCH Q:', sname, dname, aggname, sqname)

if not hits:
    print('  未命中；打印各案例 gma Q 与若干候选值：')
    for cname, x in CASES.items():
        S = s_variants(x)['S_cumsum_dev']
        print(f'   {cname}: gmaQ={GMA[cname]["Q"]:.8f}  max|S|/sqrt(n)={np.max(np.abs(S))/math.sqrt(len(x)):.8f}'
              f'  max|S|/n={np.max(np.abs(S))/len(x):.8f}  maxS-minS={S.max()-S.min():.6f}'
              f'  max|Sadj|/sqrt(n)={np.max(np.abs(s_variants(x)["S_adjusted"]))/math.sqrt(len(x)):.8f}')
    print('  尝试平方根形式 sqrt(max|S|)/sqrt(n):')
    for cname, x in CASES.items():
        S = s_variants(x)['S_cumsum_dev']
        print(f'   {cname}: sqrt(max|S|/n)={math.sqrt(np.max(np.abs(S))/len(x)):.8f}'
              f'  sqrt(max|S|/(n-1))={math.sqrt(np.max(np.abs(S))/(len(x)-1)):.8f}'
              f'  max|S|/sqrt(n-1)={np.max(np.abs(S))/math.sqrt(len(x)-1):.8f}')

print()
print('=== SNHT 候选公式搜索 ===')


def snht_candidates(x):
    n = len(x)
    xb = x.mean()
    res = {}
    for kk in range(1, n):
        x1, x2 = x[:kk], x[kk:]
        m1, m2 = x1.mean(), x2.mean()
        d1 = np.sum((x1 - m1) ** 2)
        d2 = np.sum((x2 - m2) ** 2)
        res[kk] = {
            'var_ratio_ms': (d1 / kk + d2 / (n - kk)),
            'var_ratio_ms_dev': (d1 / m1 / kk + d2 / m2 / (n - kk)),
            'sum_dev': d1 / m1 + d2 / m2,
            'sum_dev_norm': d1 / m1 / kk + d2 / m2 / (n - kk),
            'ms_ratio': (d1 / kk) / (d2 / (n - kk)) if d2 else np.nan,
        }
    tot = {
        'tot_dev': np.sum((x - xb) ** 2 / xb),
        'tot_dev_n': np.sum((x - xb) ** 2 / xb) / n,
        'tot_var': np.sum((x - xb) ** 2) / n,
        'tot_dev_norm': np.sum((x - xb) ** 2 / xb) / n,
    }
    return res, tot


for cname, x in CASES.items():
    g = GMA[cname]['SNHT']
    res, tot = snht_candidates(x)
    best = []
    for key in res[1]:
        vals = []
        for kk in res:
            v = res[kk][key]
            for tname, tv in tot.items():
                if tv == 0:
                    continue
                vals.append((abs(v / tv - g), kk, key, tname, v / tv))
        vals.sort()
        best.append(vals[0])
    print(f'  {cname}: gma={g:.8f} | ' + ' ; '.join(
        f'{k}/{tn}={v:.6f}@k{kk}' for _, kk, k, tn, v in best[:3]))
