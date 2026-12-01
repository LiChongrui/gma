# -*- coding: utf-8 -*-
"""实测 PenmanMonteith：gma 用的 273.15 K  vs  FAO-56 原文的 273.16 K。

按 gma 源码 _algos/climet/et0.py 的 ETPenmanMonteith.cal() 逐行复刻，
只把绝对温度常数从 273.15 换成 273.16，比较两者的最大相对差。
"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import csv

a_s, b_s, a = 0.25, 0.5, 0.23


def pm(prs, win, tmax, tmin, rhu, ssh, lat, day, ele, T0):
    dec = 0.409 * np.sin(2 * np.pi * day / 365 - 1.39)
    dr = 1 + 0.033 * np.cos(2 * np.pi * day / 365)
    rad = np.deg2rad(lat)
    ws = np.arccos(-np.tan(rad) * np.tan(dec))
    ra = 24 * 60 / np.pi * 0.082 * dr * (ws * np.sin(rad) * np.sin(dec)
                                         + np.cos(rad) * np.cos(dec) * np.sin(ws))
    nd = 24 * ws / np.pi
    e0_tmax = 0.6108 * np.exp((17.27 * tmax) / (tmax + 237.3))
    e0_tmin = 0.6108 * np.exp((17.27 * tmin) / (tmin + 237.3))
    es = 0.5 * (e0_tmax + e0_tmin)
    u = 4.87 * win / np.log(67.8 * 10 - 5.42)
    ea = (rhu / 100) * es
    rso = (0.75 + 2 * ele / 100000) * ra
    rs = (a_s + b_s * ssh / nd) * ra
    rn = (1 - a) * rs - (4.903 / (10 ** 9) * 0.5 * ((tmax + T0) ** 4 + (tmin + T0) ** 4)
                          * (0.34 - 0.14 * (ea ** 0.5)) * (1.35 * rs / rso - 0.35))
    rc = 0.00163 * prs * 0.1 / 2.45
    t_mean = (tmax + tmin) * 0.5
    dt = 4098 * 0.6108 * np.exp((17.27 * t_mean) / (t_mean + 237.3)) / (t_mean + 237.3) ** 2
    return (rc * 900 * u * (es - ea) / (t_mean + T0) / (dt + rc * (1 + 0.34 * u))
            + 0.408 * dt * rn / (dt + rc * (1 + 0.34 * u)))


rows = list(csv.DictReader(open(
    r'D:\github\gma\.vuepress\public\data\daily_ERA5_1991-2020.csv',
    newline='', encoding='utf-8')))
prs = np.array([float(r['pres']) for r in rows])
win = np.array([float(r['wind']) for r in rows])
tmax = np.array([float(r['tmax']) for r in rows])
tmin = np.array([float(r['tmin']) for r in rows])
rhu = np.array([float(r['rh']) for r in rows])
ssh = np.array([float(r['ssh']) for r in rows])
import datetime
day = np.array([datetime.date(int(r['date'][:4]), int(r['date'][5:7]),
                               int(r['date'][8:10])).timetuple().tm_yday for r in rows])
lat, ele = 43.8256, 836.0

gma = np.asarray(climet.et0.PenmanMonteith(prs, win, tmax, tmin, rhu, ssh,
                                            lat, day, ele)).ravel()
p315 = pm(prs, win, tmax, tmin, rhu, ssh, lat, day, ele, 273.15)
p316 = pm(prs, win, tmax, tmin, rhu, ssh, lat, day, ele, 273.16)

print('复刻校验（273.15） vs gma 3.0.4.1 :')
print('  max|gma - 复刻(273.15)| = %.3e' % np.max(np.abs(gma - p315)))
print('  max|gma - 复刻(273.16)| = %.3e' % np.max(np.abs(gma - p316)))
rel = np.abs(p316 - p315) / np.abs(p315)
print()
print('273.16 相对 273.15 的差异：')
print('  max 相对差 = %.6e' % rel.max())
print('  mean 相对差 = %.6e' % rel.mean())
print('  中位数相对差 = %.6e' % np.median(rel))
i = int(np.argmax(rel))
print('  最大差出现在 %s : gma=%.6f  FAO-56(273.16)=%.6f'
      % (rows[i]['date'], p315[i], p316[i]))
print('  绝对差 max = %.6e mm/day' % np.max(np.abs(p316 - p315)))
print('  ET0 相对差 > 1e-4 的天数: %d / %d' % (int((rel > 1e-4).sum()), len(rel)))
print('  ET0 相对差 > 1e-5 的天数: %d / %d' % (int((rel > 1e-5).sum()), len(rel)))
