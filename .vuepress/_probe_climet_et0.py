# -*- coding: utf-8 -*-
"""探针3：et0 三个函数与 Open-Meteo(ERA5) 的 FAO-56 ET0 实测对比。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import csv

CSV = r'D:\github\gma\.vuepress\public\data\daily_ERA5_1991-2020.csv'
with open(CSV, newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

dates = [r['date'] for r in rows]
pr = np.array([float(r['pr']) for r in rows])
tmax = np.array([float(r['tmax']) for r in rows])
tmin = np.array([float(r['tmin']) for r in rows])
win = np.array([float(r['wind']) for r in rows])
rh = np.array([float(r['rh']) for r in rows])
pres = np.array([float(r['pres']) for r in rows])
ssh = np.array([float(r['ssh']) for r in rows])
et0_fao = np.array([float(r['et0_fao']) for r in rows])

lat, ele = 43.8256, 836.0
doy = np.array([int(d[8:10]) + (int(d[5:7]) - 1) * 30 for d in dates])  # 近似，后面换成精确
import datetime
doy = np.array([datetime.date(int(d[:4]), int(d[5:7]), int(d[8:10])).timetuple().tm_yday for d in dates])

print('=== Hargreaves ===')
hr = climet.et0.Hargreaves(tmax, tmin, lat=lat, axis=0, start_year=1991, start_day_of_year=1)
hr = np.asarray(hr).ravel()
print('shape', hr.shape, 'mean', hr.mean(), 'vs FAO-et0 mean', et0_fao.mean())
print('first 5', hr[:5], et0_fao[:5])

print('=== PenmanMonteith ===')
pm = climet.et0.PenmanMonteith(pres, win, tmax, tmin, rh, ssh, lat, doy, ele)
pm = np.asarray(pm).ravel()
print('shape', pm.shape, 'mean', pm.mean(), 'vs FAO-et0 mean', et0_fao.mean())
print('first 5', pm[:5], et0_fao[:5])
ok = np.isfinite(pm) & np.isfinite(et0_fao)
print('corr', np.corrcoef(pm[ok], et0_fao[ok])[0, 1], 'bias', (pm[ok] - et0_fao[ok]).mean())
print('sum pm', pm.sum(), 'sum et0_fao', et0_fao.sum())

print('=== Thornthwaite (月均温) ===')
tem = []
for r in rows:
    tem.append(float(r['tmean']))
# 月均温
mf = {}
for d, t in zip(dates, tem):
    mf.setdefault(d[:7], []).append(t)
keys = sorted(mf)
tmean_m = np.array([np.mean(mf[k]) for k in keys])
tw = climet.et0.Thornthwaite(tmean_m, lat=lat, axis=0, start_year=1991, start_month=1)
tw = np.asarray(tw).ravel()
print('shape', tw.shape, 'first 6', tw[:6])
print('annual sum (mm/yr):', tw.sum())
# 对比：ERA5 月 ET0 之和
me = {}
for d, e in zip(dates, et0_fao):
    me.setdefault(d[:7], []).append(e)
et0_m = np.array([sum(me[k]) for k in keys])
print('ERA5 monthly et0 first 6:', et0_m[:6], 'annual:', et0_m.sum())
print('corr', np.corrcoef(tw, et0_m)[0, 1])
