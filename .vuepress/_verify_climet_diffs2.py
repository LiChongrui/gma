# -*- coding: utf-8 -*-
"""第二阶段：Hargreaves 函数形态识别 + Buishand LL/U 公式识别。"""
import sys, os
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np

SEP = '=' * 78
lat = 43.8256


def hg(tmax, tmin, day=1, start_year=1991, start_day_of_year=1):
    """单日 Hargreaves。start_day_of_year=day 使数组首元素对应 day。"""
    tmax = np.atleast_1d(np.asarray(tmax, dtype=float))
    tmin = np.atleast_1d(np.asarray(tmin, dtype=float))
    out = np.asarray(climet.et0.Hargreaves(
        tmax, tmin, lat=lat, axis=0,
        start_year=start_year, start_day_of_year=start_day_of_year)).ravel()
    return out


print(SEP); print('A. Hargreaves 函数形态：ET0 = K * (Tmean+c)^a * dT^e * Ra(lat,day)?'); print(SEP)

# --- 1) 变 dT，固定 Tmean，看指数 e
day = 200
base_tm, base_dt = 20.0, 10.0
dts = np.array([2.0, 4.0, 6.0, 8.0, 10.0, 12.0, 14.0])
tmax = base_tm + base_dt / 2 + dts / 2
tmin = base_tm - base_dt / 2 + dts / 2
et = hg(tmax, tmin, day=day, start_day_of_year=day)
p = np.polyfit(np.log(dts), np.log(et), 1)
print('  固定 Tmean=%.1f, day=%d:  log-log 斜率 e = %.6f  (FAO-56 为 0.408)' % (base_tm, day, p[0]))

# --- 2) 变 Tmean，固定 dT，看温度项
dts2 = 10.0
tms = np.array([-10.0, 0.0, 5.0, 10.0, 15.0, 20.0, 25.0, 30.0])
tmax = tms + dts2 / 2
tmin = tms - dts2 / 2
et = hg(tmax, tmin, day=day, start_day_of_year=day)
# ET0 = K*(Tmean+c)*dT^e*Ra -> 对 Tmean 线性
A = np.column_stack([tms, np.ones_like(tms)])
coef, *_ = np.linalg.lstsq(A, et, rcond=None)
print('  固定 dT=%.1f:  ET0 = %.6f * Tmean + %.6f   -> c = %.4f (FAO-56 为 17.8)'
      % (dts2, coef[0], coef[1], -coef[1] / coef[0]))
resid = np.abs(A @ coef - et).max()
print('       线性拟合残差 %.3e (相对 %.2e)' % (resid, resid / et.max()))

# --- 3) 变纬度，看 Ra
days = 200
print('  纬度扫描（day=%d, Tmean=20, dT=10）：' % days)
for l in (10.0, 20.0, 30.0, 43.8256, 50.0):
    tmax = np.array([25.0]); tmin = np.array([15.0])
    o = np.asarray(climet.et0.Hargreaves(
        tmax, tmin, lat=l, axis=0, start_year=1991,
        start_day_of_year=days)).ravel()[0]
    ra = np.asarray(climet.astronomy.solar_radiation_flux_oa(days, l)).ravel()[0]
    print('    lat=%7.3f  ET0=%.6f  Ra=%.6f  ET0/Ra=%.6f' % (l, o, ra, o / ra))

# --- 4) 反推 K 与 Ra
print(SEP); print('B. 反推 Hargreaves 内部实际用的 Ra'); print(SEP)
n = 365
d = np.genfromtxt(r'D:\github\gma\.vuepress\public\data\daily_ERA5_1991-2020.csv',
                   delimiter=',', names=True, dtype=None, encoding='utf-8')
tmax = d['tmax'][:n]; tmin = d['tmin'][:n]
et0 = np.asarray(climet.et0.Hargreaves(tmax, tmin, lat=lat, axis=0,
                                        start_year=1991, start_day_of_year=1)).ravel()
days = np.arange(1, n + 1)
ra_g = np.asarray(climet.astronomy.solar_radiation_flux_oa(days, lat)).ravel()
dr_fao = 1.0 + 0.033 * np.cos(2 * np.pi * days / 365.0)
tm = (tmax + tmin) / 2.0
dt = tmax - tmin

for e in (0.408, 0.5):
    for cc in (17.8,):
        K = et0 / ((tm + cc) * dt ** e * ra_g)
        print('  e=%.3f: K=ET0/((Tm+%.1f)*dT^e*Ra_gma)  min %.8f max %.8f mean %.8f  std/mean %.4f'
              % (e, cc, K.min(), K.max(), K.mean(), K.std() / K.mean()))
# 若 Ra 内部用 gma 的倒数 dr
phi = np.radians(lat); Gsc = 0.0820
decl = np.asarray(climet.astronomy.declination(days)).ravel()
ws = np.asarray(climet.astronomy.time_angle(days, lat)).ravel()
def ra_man(dr):
    return (24 * 60 / np.pi) * Gsc * dr * (ws * np.sin(phi) * np.sin(decl)
                                           + np.cos(phi) * np.cos(decl) * np.sin(ws))
for nm, dr in (('dr_fao', dr_fao), ('dr_gma(=1/dr_fao)', 1.0 / dr_fao)):
    R = ra_man(dr)
    for e in (0.408,):
        K = et0 / ((tm + 17.8) * dt ** e * R)
        print('  Ra=%-22s e=%.3f: K min %.8f max %.8f mean %.8f std/mean %.4f'
              % (nm, e, K.min(), K.max(), K.mean(), K.std() / K.mean()))
# 反解指数 e（假设 K 恒定、Ra 正确）
print('  -- 反解 dT 指数（令 K=0.0023、Ra=Ra_gma，逐日反推 e）--')
e_est = np.log(et0 / (0.0023 * (tm + 17.8) * ra_g)) / np.log(dt)
print('     逐日 e: min %.4f max %.4f mean %.4f std %.4f' % (e_est.min(), e_est.max(), e_est.mean(), e_est.std()))
e_const = np.log(et0.mean() / (0.0023 * (tm + 17.8).mean() * ra_g.mean())) / np.log(dt.mean())
print('     用均值估的 e ≈ %.4f' % e_const)

print(SEP); print('C. Buishand LL Ration / U 的公式识别'); print(SEP)

def buis(a, m):
    r = climet.diagnosis.Buishand(np.asarray(a, float), axis=0, method=m)
    return getattr(r, r._fields[0]), r.loc

rng = np.random.default_rng(2024)
cases = {
    'step': np.concatenate([np.full(100, 10.0), np.full(100, 20.0)]),
    'trend': np.arange(200) * 1.0 + 50,
    'rw': np.cumsum(rng.normal(0, 1, 150)),
    'normal': rng.normal(10, 3, 200),
}
import csv
with open(r'D:\github\gma\.vuepress\public\data\monthly_ERA5_1991-2020.csv',
          newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
cases['era5'] = np.array([float(r['pr']) for r in rows])

for nm, a in cases.items():
    ll, llloc = buis(a, 'LL Ration')
    u, uloc = buis(a, 'U')
    print('  %-7s LL=%.9f(loc=%d)  U=%.9f(loc=%d)' % (nm, ll, llloc, u, uloc))

print()
print('  -- LL Ration 候选公式 --')
for nm, a in cases.items():
    n = len(a); xb = a.mean()
    S = np.concatenate([[0.0], np.cumsum(a - xb)])
    k = np.arange(1, n + 1)
    ss = np.sqrt(((a - xb) ** 2).sum())
    target = buis(a, 'LL Ration')[0]
    cands = {
        'max|S_k|/(k*sqrt(n))': (np.abs(S[1:]) / (k * np.sqrt(n))).max(),
        'max|S_k|/k/sqrt(n)': (np.abs(S[1:]) / k / np.sqrt(n)).max(),
        'max|S_k|/k^2': (np.abs(S[1:]) / k ** 2).max(),
        'max|S_k|/k': (np.abs(S[1:]) / k).max(),
        'max|S_k|/(sqrt(SS)*k)': (np.abs(S[1:]) / ss / k).max(),
        'max|S_k|/(sqrt(SS)*k^2)': (np.abs(S[1:]) / ss / k ** 2).max(),
        'max|S_k|/(k*sqrt(SS))': (np.abs(S[1:]) / (k * ss)).max(),
        'max|S_k|*k/(n*sqrt(SS))': (np.abs(S[1:]) * k / (n * ss)).max(),
        'max|S_k|/sqrt(n)/sqrt(SS)': (np.abs(S[1:]) / np.sqrt(n) / ss).max(),
        'max|S_k|/(n-k)': (np.abs(S[1:]) / (n - k)).max(),
        'max|S_k|/(k*(n-k))': (np.abs(S[1:]) / (k * (n - k))).max(),
        'max|(1/k^2) sum S_i|': np.abs(np.cumsum(S[1:]) / k ** 2).max(),
        'max|(1/k) sum S_i|': np.abs(np.cumsum(S[1:]) / k).max(),
        'max|S_k|/k^2 * n': (np.abs(S[1:]) / k ** 2 * n).max(),
        'max|S_k|/k * (k/n)': (np.abs(S[1:]) / k * (k / n)).max(),
    }
    best = sorted(cands.items(), key=lambda kv: abs(kv[1] - target))[:3]
    print('    %-7s target=%.9f   最接近: %s' % (nm, target,
          '  |  '.join('%s=%.9f(d=%.1e)' % (kk, vv, abs(vv - target)) for kk, vv in best)))

print()
print('  -- U 候选公式 --')
for nm, a in cases.items():
    n = len(a); xb = a.mean()
    S = np.concatenate([[0.0], np.cumsum(a - xb)])
    k = np.arange(1, n + 1)
    ss = np.sqrt(((a - xb) ** 2).sum())
    target = buis(a, 'U')[0]
    cands = {
        'max|(n-2k)S_k/(k(n-k))|/sqrt(n)': (np.abs((n - 2 * k) * S[1:] / (k * (n - k))) / np.sqrt(n)).max(),
        'max|(n-2k)S_k/(k(n-k))|': (np.abs((n - 2 * k) * S[1:] / (k * (n - k)))).max(),
        'max|(n-2k)S_k/(k(n-k))|/sqrt(SS)': (np.abs((n - 2 * k) * S[1:] / (k * (n - k))) / ss).max(),
        'max|S_k|*|n-2k|/(k(n-k))/sqrt(n)': (np.abs(S[1:]) * np.abs(n - 2 * k) / (k * (n - k)) / np.sqrt(n)).max(),
        'max|S_k|*|n-2k|/(k*n)': (np.abs(S[1:]) * np.abs(n - 2 * k) / (k * n)).max(),
        'max|S_k|*|n-2k|/(k*sqrt(n))': (np.abs(S[1:]) * np.abs(n - 2 * k) / (k * np.sqrt(n))).max(),
        'max|S_k|*|n-2k|/k': (np.abs(S[1:]) * np.abs(n - 2 * k) / k).max(),
        'max|S_k|/sqrt(SS)*|n-2k|/(k(n-k))': (np.abs(S[1:]) / ss * np.abs(n - 2 * k) / (k * (n - k))).max(),
        'max|S_k|/sqrt(n)*|n-2k|/k': (np.abs(S[1:]) / np.sqrt(n) * np.abs(n - 2 * k) / k).max(),
        'max|(n-2k)S_k|/(k(n-k))/sqrt(n)': (np.abs((n - 2 * k) * S[1:]) / (k * (n - k)) / np.sqrt(n)).max(),
    }
    best = sorted(cands.items(), key=lambda kv: abs(kv[1] - target))[:3]
    print('    %-7s target=%.9f   最接近: %s' % (nm, target,
          '  |  '.join('%s=%.9f(d=%.1e)' % (kk, vv, abs(vv - target)) for kk, vv in best)))
