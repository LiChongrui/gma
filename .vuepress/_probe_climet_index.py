# -*- coding: utf-8 -*-
"""探针6：Hargreaves 核对 + index / diagnosis 函数行为。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import math
import csv

np.set_printoptions(precision=4, suppress=True)
MID = np.array([15, 46, 74, 105, 135, 166, 196, 227, 258, 288, 319, 349])

# ---------- Hargreaves ----------
lat = 34.6
doy = np.arange(1, 366)
phi = math.radians(lat)
delta = 0.409 * np.sin(2 * np.pi * doy / 365 - 1.39)
dr = 1 + 0.033 * np.cos(2 * np.pi * doy / 365)
ws = np.arccos(np.clip(-np.tan(phi) * np.tan(delta), -1, 1))
Ra = (24 * 60 / math.pi) * 0.0820 * dr * (ws * np.sin(phi) * np.sin(delta)
                                        + np.cos(phi) * np.cos(delta) * np.sin(ws))
tmax = np.array([5., 8., 12., 17., 21., 25., 27., 26., 21., 15., 9., 5.])
tmin = tmax - 8
tmean = (tmax + tmin) / 2
hg_std = 0.0023 * (tmean + 17.8) * (tmax - tmin) ** 0.408 * Ra[MID - 1]
hg_gma = np.asarray(climet.et0.Hargreaves(tmax, tmin, lat=lat, axis=0,
                                         start_year=2000, start_day_of_year=1)).ravel()
print('=== Hargreaves ===')
print('std :', hg_std)
print('gma :', hg_gma)
print('ratio:', hg_gma / hg_std)

# ---------- 载入月尺度序列 ----------
with open(r'D:\github\gma\.vuepress\public\data\monthly_ERA5_1991-2020.csv',
          newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])
tem = np.array([float(r['tmean']) for r in rows])
et0 = np.array([float(r['et0_fao']) for r in rows])
print()
print('=== SPI ===')
spi = np.asarray(climet.index.SPI(pre, axis=0, scale=1, periodicity=12)).ravel()
print('shape', spi.shape, 'mean %.4f std %.4f min %.3f max %.3f' %
      (spi.mean(), spi.std(), spi.min(), spi.max()))
print('first 15:', spi[:15])
print('sample years:', rows[0]['date'], rows[11]['date'], rows[12]['date'])

print()
print('=== SPEI (需要 PET 序列，用 ERA5 et0 近似) ===')
try:
    spei = np.asarray(climet.index.SPEI(pre, et0, axis=0, scale=1, periodicity=12)).ravel()
    print('shape', spei.shape, 'mean %.4f std %.4f' % (spei.mean(), spei.std()))
    print('first 15:', spei[:15])
except Exception as e:
    print('ERR', type(e).__name__, e)

print()
print('=== SWAP ===')
try:
    sw = np.asarray(climet.index.SWAP(pre, axis=0)).ravel()
    print('shape', sw.shape, 'mean %.4f std %.4f' % (sw.mean(), sw.std()))
    print('first 15:', sw[:15])
except Exception as e:
    print('ERR', type(e).__name__, e)

print()
print('=== PAP / PCI / RMI ===')
pap = np.asarray(climet.index.PAP(pre, axis=0)).ravel()
pci = np.asarray(climet.index.PCI(pre, axis=0)).ravel()
print('PAP first 15:', pap[:15])
print('PCI first 15:', pci[:15])
try:
    rmi = np.asarray(climet.index.RMI(pre, et0, axis=0)).ravel()
    print('RMI first 15:', rmi[:15])
except Exception as e:
    print('RMI ERR', type(e).__name__, e)

print()
print('=== CWDI ===')
etc = np.full_like(pre, 80.0)
try:
    cwdi = np.asarray(climet.index.CWDI(pre, etc, axis=0)).ravel()
    print('shape', cwdi.shape, 'first 15:', cwdi[:15])
except Exception as e:
    print('ERR', type(e).__name__, e)

print()
print('=== diagnosis ===')
for nm in ('MannKendall', 'Pettitt', 'Buishand', 'SNHT'):
    f = getattr(climet.diagnosis, nm)
    import inspect
    print('---', nm, inspect.signature(f))
    try:
        res = f(pre, axis=0)
        print('   type:', type(res).__name__)
        print('   fields:', getattr(res, '_fields', None))
        print('   value:', res)
    except Exception as e:
        print('   ERR', type(e).__name__, e)
