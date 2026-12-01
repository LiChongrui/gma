# -*- coding: utf-8 -*-
"""探针8：Hargreaves 逐点因子结构 + CWDI/SWAP/diagnosis 行为。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import math
import csv
import datetime

np.set_printoptions(precision=4, suppress=True)

CSV = r'D:\github\gma\.vuepress\public\data\daily_ERA5_1991-2020.csv'
with open(CSV, newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
dates = [r['date'] for r in rows]
tmax = np.array([float(r['tmax']) for r in rows])
tmin = np.array([float(r['tmin']) for r in rows])
pr = np.array([float(r['pr']) for r in rows])
srad = np.array([float(r['srad']) for r in rows])
lat, ele = 43.8256, 836.0
doy = np.array([datetime.date(int(d[:4]), int(d[5:7]), int(d[8:10])).timetuple().tm_yday for d in dates])

hg = np.asarray(climet.et0.Hargreaves(tmax, tmin, lat=lat, axis=0,
                                      start_year=1991, start_day_of_year=1)).ravel()
phi = math.radians(lat)
d = np.arange(1, 367)
delta = 0.409 * np.sin(2 * np.pi * d / 365 - 1.39)
ws = np.arccos(np.clip(-np.tan(phi) * np.tan(delta), -1, 1))
Rso = (0.75 + 2e-5 * ele) * (24 * 60 / math.pi) * 0.0820 * (1 + 0.033 * np.cos(2 * np.pi * d / 365)) * (
    ws * np.sin(phi) * np.sin(delta) + np.cos(phi) * np.cos(delta) * np.sin(ws))
Tmean = (tmax + tmin) / 2
dt = (tmax - tmin)
core = (Tmean + 17.8) * dt ** 0.408
valid = np.isfinite(hg) & (core > 0)

for label, rad in (('Ra', None), ('Rso', Rso), ('Rs(ERA5)', srad)):
    if label == 'Ra':
        r = (24 * 60 / math.pi) * 0.0820 * (1 + 0.033 * np.cos(2 * np.pi * d / 365)) * (
            ws * np.sin(phi) * np.sin(delta) + np.cos(phi) * np.cos(delta) * np.sin(ws))
    else:
        r = rad
    rr = r[doy - 1]
    K = np.where(valid, hg / (core * rr), np.nan)
    print(f'Hargreaves K with {label:10s}: mean={np.nanmean(K):.8f} std={np.nanstd(K):.2e} '
          f'min={np.nanmin(K):.6f} max={np.nanmax(K):.6f}  K/0.0023={np.nanmean(K)/0.0023:.4f}')

# 看逐月中位 K（用 Ra）
r = (24 * 60 / math.pi) * 0.0820 * (1 + 0.033 * np.cos(2 * np.pi * d / 365)) * (
    ws * np.sin(phi) * np.sin(delta) + np.cos(phi) * np.cos(delta) * np.sin(ws))
K = np.where(valid, hg / (core * r[doy - 1]), np.nan)
print('\n各月中位 K (Ra):')
for m in range(1, 13):
    sel = [i for i in range(len(dates)) if int(dates[i][5:7]) == m and valid[i]]
    print(f'  {m:2d}月  median K={np.median(K[sel]):.8f}  n={len(sel)}')

print('\n=== CWDI ===')
with open(r'D:\github\gma\.vuepress\public\data\monthly_ERA5_1991-2020.csv',
          newline='', encoding='utf-8') as f:
    mrows = list(csv.DictReader(f))
et0_m = np.array([float(r['et0_fao']) for r in mrows])
etc_daily = np.repeat(et0_m / 30.0, 30)[:200]
for n in (50, 55, 100):
    try:
        r_ = np.asarray(climet.index.CWDI(pr[:n], etc_daily[:n], axis=0)).ravel()
        print(f'  n={n}: shape {r_.shape} head {r_[:6]}')
    except Exception as e:
        print(f'  n={n}: ERR {type(e).__name__}: {e}')

print('\n=== SWAP (逐日) ===')
for n in (365 * 5, 365 * 30):
    try:
        r_ = np.asarray(climet.index.SWAP(pr[:n], axis=0)).ravel()
        print(f'  n={n}: nan%={np.isnan(r_).mean()*100:.1f} head {r_[:5]}')
    except Exception as e:
        print(f'  n={n}: ERR {type(e).__name__}: {e}')

print('\n=== diagnosis ===')
mpre = np.array([float(r['pr']) for r in mrows])
for nm in ('MannKendall', 'Pettitt', 'Buishand', 'SNHT'):
    res = getattr(climet.diagnosis, nm)(mpre, axis=0)
    print('---', nm, type(res).__name__, getattr(res, '_fields', None))
    for fld in (getattr(res, '_fields', None) or ()):
        v = getattr(res, fld)
        if isinstance(v, np.ndarray):
            print(f'   {fld}: array shape={v.shape} first3={v[:3]} last2={v[-2:]}')
        else:
            print(f'   {fld}: {v!r}')
