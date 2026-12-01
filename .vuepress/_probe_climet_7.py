# -*- coding: utf-8 -*-
"""探针7：Hargreaves 系数反推 + SWAP/CWDI 输入要求 + diagnosis 输出结构。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import math
import csv
import inspect

np.set_printoptions(precision=4, suppress=True)

CSV = r'D:\github\gma\.vuepress\public\data\daily_ERA5_1991-2020.csv'
with open(CSV, newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
dates = [r['date'] for r in rows]
tmax = np.array([float(r['tmax']) for r in rows])
tmin = np.array([float(r['tmin']) for r in rows])
pr = np.array([float(r['pr']) for r in rows])
et0 = np.array([float(r['et0_fao']) for r in rows])

lat, ele = 43.8256, 836.0
import datetime
doy = np.array([datetime.date(int(d[:4]), int(d[5:7]), int(d[8:10])).timetuple().tm_yday for d in dates])

# ---- Hargreaves: 逐日 ----
hg = np.asarray(climet.et0.Hargreaves(tmax, tmin, lat=lat, axis=0,
                                      start_year=1991, start_day_of_year=1)).ravel()
phi = math.radians(lat)
d = np.arange(1, 367)
delta = 0.409 * np.sin(2 * np.pi * d / 365 - 1.39)
dr = 1 + 0.033 * np.cos(2 * np.pi * d / 365)
ws = np.arccos(np.clip(-np.tan(phi) * np.tan(delta), -1, 1))
Ra = (24 * 60 / math.pi) * 0.0820 * dr * (ws * np.sin(phi) * np.sin(delta)
                                        + np.cos(phi) * np.cos(delta) * np.sin(ws))
Tmean = (tmax + tmin) / 2
ra_day = Ra[doy - 1]
base = (Tmean + 17.8) * (tmax - tmin) ** 0.408 * ra_day
K = hg / base
print('=== Hargreaves 系数反推 ===')
print('K mean %.8f  std %.2e  min %.6f max %.6f' % (K.mean(), K.std(), K.min(), K.max()))
print('K/0.0023 = %.5f' % (K.mean() / 0.0023))
print('前5天 gma:', hg[:5], ' Ra:', ra_day[:5], ' Tmean:', Tmean[:5])
std_hg = 0.0023 * base
print('gma 合计 %.1f  FAO标准合计 %.1f  比值 %.4f' % (hg.sum(), std_hg.sum(), hg.sum() / std_hg.sum()))

# ---- SWAP ----
print()
print('=== SWAP 输入要求 ===')
print(inspect.getdoc(climet.index.SWAP))
for n in (365, 365 * 30, 365 * 30 + 10):
    x = pr[:n]
    try:
        r = np.asarray(climet.index.SWAP(x, axis=0)).ravel()
        print(f'  n={n:6d} -> nan%={np.isnan(r).mean()*100:.1f}  head={r[:3]}')
    except Exception as e:
        print(f'  n={n:6d} -> ERR {type(e).__name__}: {e}')

print()
print('=== CWDI 输入要求 ===')
print(inspect.getdoc(climet.index.CWDI))
for n in (50, 60, 365):
    x = pr[:n]
    y = et0[:n]
    try:
        r = np.asarray(climet.index.CWDI(x, y, axis=0)).ravel()
        print(f'  n={n:4d} -> shape {r.shape} head {r[:5]}')
    except Exception as e:
        print(f'  n={n:4d} -> ERR {type(e).__name__}: {e}')

print()
print('=== diagnosis 输出结构 ===')
with open(r'D:\github\gma\.vuepress\public\data\monthly_ERA5_1991-2020.csv',
          newline='', encoding='utf-8') as f:
    mrows = list(csv.DictReader(f))
mpre = np.array([float(r['pr']) for r in mrows])
for nm in ('MannKendall', 'Pettitt', 'Buishand', 'SNHT'):
    f_ = getattr(climet.diagnosis, nm)
    res = f_(mpre, axis=0)
    print('---', nm, type(res).__name__, getattr(res, '_fields', None))
    if hasattr(res, '_fields'):
        for fld in res._fields:
            v = getattr(res, fld)
            if isinstance(v, np.ndarray):
                print(f'   {fld}: array shape={v.shape} first3={v[:3]}')
            else:
                print(f'   {fld}: {v!r}')
