# -*- coding: utf-8 -*-
"""第三阶段：钉死 Hargreaves 的精确形式 + 识别 Buishand LL/U 公式。"""
import sys, os, itertools
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import csv

SEP = '=' * 78
lat = 43.8256


def hg(tmax, tmin, day, lat=lat):
    tmax = np.atleast_1d(np.asarray(tmax, float))
    tmin = np.atleast_1d(np.asarray(tmin, float))
    return np.asarray(climet.et0.Hargreaves(
        tmax, tmin, lat=lat, axis=0, start_year=1991,
        start_day_of_year=day)).ravel()


print(SEP); print('A. Hargreaves 精确形式'); print(SEP)
# A1: 变 dT 定指数（用极宽 dT 范围）
day = 200
dts = np.array([1.0, 2.0, 4.0, 8.0, 16.0, 25.0])
tmax = 20.0 + dts / 2
tmin = 20.0 - dts / 2
et = hg(tmax, tmin, day)
ra = np.asarray(climet.astronomy.solar_radiation_flux_oa(day, lat)).ravel()
e = np.log(et / (ra * 37.8)) / np.log(dts)          # 先假设系数为 0.0023*(Tm+17.8)=0.0023*37.8
print('  若 K=0.0023, (Tm+17.8)=37.8: 逐点反解指数 e =', np.round(e, 6))
e2 = np.log(et / (ra * 0.0023 * 37.8)) / np.log(dts)
print('  逐点 e（K=0.0023）:', np.round(e2, 6), ' -> 取值是否恒为 0.5 ?', np.allclose(e2, 0.5, atol=1e-9))
# A2: 反解 K（假设 e=0.5, (Tm+17.8)）
K = et / (ra * (20.0 + 17.8) * dts ** 0.5)
print('  反解 K (e=0.5, Tm+17.8): ', np.round(K, 10))
print('  0.0023*0.408 = %.10f' % (0.0023 * 0.408))
# A3: 全年 365 天反解 K
n = 365
d = np.genfromtxt(r'D:\github\gma\.vuepress\public\data\daily_ERA5_1991-2020.csv',
                   delimiter=',', names=True, dtype=None, encoding='utf-8')
tmax, tmin = d['tmax'][:n], d['tmin'][:n]
et0 = np.asarray(climet.et0.Hargreaves(tmax, tmin, lat=lat, axis=0,
                                        start_year=1991, start_day_of_year=1)).ravel()
days = np.arange(1, n + 1)
ra_all = np.asarray(climet.astronomy.solar_radiation_flux_oa(days, lat)).ravel()
tm = (tmax + tmin) / 2.0
dt = tmax - tmin
K365 = et0 / (ra_all * (tm + 17.8) * dt ** 0.5)
print('  全年 365 天反解 K: min %.12f max %.12f  (相对极差 %.2e)'
      % (K365.min(), K365.max(), (K365.max() - K365.min()) / K365.mean()))
# 与 FAO-56 式的逐日比
fao = 0.0023 * (tm + 17.8) * dt ** 0.408 * ra_all
ratio = et0 / fao
print('  gma / FAO-56式 逐日比值: min %.4f max %.4f mean %.4f' % (ratio.min(), ratio.max(), ratio.mean()))
print('    比值与 dT 的关系: ratio / dt^(0.5-0.408) 应 = K/0.0023 = %.6f'
      % (K365.mean() / 0.0023))
chk = ratio / dt ** (0.5 - 0.408)
print('    实测: min %.6f max %.6f -> 恒为 %.6f ?'
      % (chk.min(), chk.max(), K365.mean() / 0.0023))
print('  年均: gma %.4f mm/d ; FAO-56 标准式 %.4f mm/d ; ERA5 官方 ET0 %.4f mm/d'
      % (et0.mean(), fao.mean(), d['et0_fao'][:n].mean()))
print('  gma/FAO56 = %.4f ; gma/ERA5 = %.4f'
      % (et0.mean() / fao.mean(), et0.mean() / d['et0_fao'][:n].mean()))

print(SEP); print('B. Buishand LL Ration / U 公式识别'); print(SEP)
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
    tg[nm] = (getattr(r1, r1._fields[0]), getattr(r2, r2._fields[0]))
    print('  %-7s LL=%.9f  U=%.9f' % (nm, tg[nm][0], tg[nm][1]))

# 候选公式生成器：名字 -> f(a) -> value
def make_cands():
    C = {}
    for nm in ('LL', 'U'):
        C[nm] = {}

    def add(nm, name, fn):
        C[nm][name] = fn

    # --- LL 候选
    add('LL', 'max|S_k|/(k*sd_pop)', lambda a, S, k, ss, n: (np.abs(S[1:]) / (k * ss / np.sqrt(n))).max())
    add('LL', 'max|S_k|/(k*sd_sample)', lambda a, S, k, ss, n: (np.abs(S[1:]) / (k * ss / np.sqrt(n - 1))).max())
    add('LL', 'max|S_k|/k/sd_pop', lambda a, S, k, ss, n: (np.abs(S[1:]) / k / (ss / np.sqrt(n))).max())
    add('LL', 'max|S_k|/(k*sqrt(n))', lambda a, S, k, ss, n: (np.abs(S[1:]) / (k * np.sqrt(n))).max())
    add('LL', 'max|S_k|/k/sqrt(n)', lambda a, S, k, ss, n: (np.abs(S[1:]) / k / np.sqrt(n)).max())
    add('LL', 'max|S_k|/k^2', lambda a, S, k, ss, n: (np.abs(S[1:]) / k ** 2).max())
    add('LL', 'max|S_k|/(k*sqrt(SS))', lambda a, S, k, ss, n: (np.abs(S[1:]) / (k * ss)).max())
    add('LL', 'max|S_k|/k/sqrt(SS)', lambda a, S, k, ss, n: (np.abs(S[1:]) / k / ss).max())
    add('LL', 'max|S_k|/(k*sd_pop*sqrt(n))', lambda a, S, k, ss, n: (np.abs(S[1:]) / (k * (ss / np.sqrt(n)) * np.sqrt(n))).max())
    add('LL', 'max|mean(S_1..S_k)|/sd_pop', lambda a, S, k, ss, n: (np.abs(np.cumsum(S[1:]) / k) / (ss / np.sqrt(n))).max())
    add('LL', 'max|S_k|/k/(sd_pop) with sqrt(n) ', lambda a, S, k, ss, n: (np.abs(S[1:]) / k / (ss / np.sqrt(n)) / np.sqrt(n)).max())
    # --- U 候选
    add('U', 'max|(n-2k)S_k/(k(n-k))|/sqrt(n)', lambda a, S, k, ss, n: (np.abs((n - 2 * k) * S[1:] / (k * (n - k))) / np.sqrt(n)).max())
    add('U', 'max|(n-2k)S_k/(k(n-k))|/sd_pop', lambda a, S, k, ss, n: (np.abs((n - 2 * k) * S[1:] / (k * (n - k))) / (ss / np.sqrt(n))).max())
    add('U', 'max|(n-2k)S_k/(k(n-k))|/sqrt(SS)', lambda a, S, k, ss, n: (np.abs((n - 2 * k) * S[1:] / (k * (n - k))) / ss).max())
    add('U', 'max|(n-2k)S_k/(k(n-k))|', lambda a, S, k, ss, n: (np.abs((n - 2 * k) * S[1:] / (k * (n - k)))).max())
    add('U', 'max|(n-2k)S_k|/k/sqrt(n)', lambda a, S, k, ss, n: (np.abs((n - 2 * k) * S[1:]) / k / np.sqrt(n)).max())
    add('U', 'max|(n-2k)S_k|/k/sd_pop', lambda a, S, k, ss, n: (np.abs((n - 2 * k) * S[1:]) / k / (ss / np.sqrt(n))).max())
    add('U', 'max|(n-2k)S_k|/(k*sqrt(SS))', lambda a, S, k, ss, n: (np.abs((n - 2 * k) * S[1:]) / (k * ss)).max())
    add('U', 'max|S_k|*|n-2k|/(k(n-k))/sqrt(n)', lambda a, S, k, ss, n: (np.abs(S[1:]) * np.abs(n - 2 * k) / (k * (n - k)) / np.sqrt(n)).max())
    add('U', 'max|S_k|*|n-2k|/(k(n-k))/sd_pop', lambda a, S, k, ss, n: (np.abs(S[1:]) * np.abs(n - 2 * k) / (k * (n - k)) / (ss / np.sqrt(n))).max())
    add('U', 'max|S_k|*|n-2k|/(k*n)/sqrt(n)', lambda a, S, k, ss, n: (np.abs(S[1:]) * np.abs(n - 2 * k) / (k * n) / np.sqrt(n)).max())
    add('U', 'max|S_k|*|n-2k|/(k*n)/sd_pop', lambda a, S, k, ss, n: (np.abs(S[1:]) * np.abs(n - 2 * k) / (k * n) / (ss / np.sqrt(n))).max())
    return C

C = make_cands()
for which, idx in (('LL', 0), ('U', 1)):
    print()
    print('  --- %s 候选公式（要求 5 个案例全部吻合）---' % which)
    scored = []
    for name, fn in C[which].items():
        errs = []
        ok = True
        for nm, a in cases.items():
            a = np.asarray(a, float)
            n = len(a); xb = a.mean()
            S = np.concatenate([[0.0], np.cumsum(a - xb)])
            k = np.arange(1, n + 1)
            ss = np.sqrt(((a - xb) ** 2).sum())
            try:
                v = fn(a, S, k, ss, n)
            except Exception:
                ok = False; break
            if not np.isfinite(v):
                ok = False; break
            errs.append(abs(v - tg[nm][idx]))
        if not ok:
            continue
        scored.append((max(errs), name, errs))
    scored.sort()
    for mx, name, errs in scored[:5]:
        print('    %-42s 最大偏差 %.3e   各案例: %s'
              % (name, mx, ', '.join('%s=%.1e' % (nm, e) for nm, e in zip(cases, errs))))

print(SEP); print('C. U 的解析尝试：max|(n-2k)S_k/(k(n-k))| 的取值范围诊断'); print(SEP)
for nm, a in cases.items():
    a = np.asarray(a, float); n = len(a); xb = a.mean()
    S = np.concatenate([[0.0], np.cumsum(a - xb)])
    k = np.arange(1, n + 1)
    core = np.abs((n - 2 * k) * S[1:] / (k * (n - k)))
    tgt = tg[nm][1]
    print('  %-7s gma U=%.9f ; core max=%.6f ; core/target=%.6f ; n=%d ; target/n=%.6f ; target/sqrt(n)=%.6f'
          % (nm, tgt, core.max(), core.max() / tgt, n, tgt / n, tgt / np.sqrt(n)))
