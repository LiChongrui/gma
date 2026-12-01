# -*- coding: utf-8 -*-
"""探针4b：用完整 12 个月序列反推 Thornthwaite 实现。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import math

np.set_printoptions(precision=4, suppress=True)

def fao56(tmean_m, lat):
    """FAO-56 Thornthwaite (1948): PET = a (10 Tm / I)^10 (L / lambda), a = 6.75e-7 I^3"""
    phi = math.radians(lat)
    doy = np.arange(1, 366)
    delta = 0.409 * np.sin(2 * np.pi * doy / 365 - 1.39)
    ws = np.arccos(np.clip(-np.tan(phi) * np.tan(delta), -1, 1))
    N = 24 / np.pi * ws
    mid = np.array([15, 46, 74, 105, 135, 166, 196, 227, 258, 288, 319, 349])
    Nm = N[mid - 1]
    I = np.sum((np.maximum(tmean_m, 0) / 5) ** 1.514)
    lam = 1 + math.sin(math.radians(lat) / 4)
    a = 6.75e-7 * I ** 3
    return a * (10 * tmean_m / I) ** 10 * (Nm / lam), I, lam, Nm

cases = {
    'warm':  np.array([5., 8., 12., 17., 21., 25., 27., 26., 21., 15., 9., 5.]),
    'mild':  np.array([2., 4., 8., 12., 16., 20., 22., 21., 17., 12., 6., 3.]),
    'cold':  np.array([-8., -4., 2., 9., 14., 18., 20., 19., 13., 5., -2., -6.]),
}
for name, t in cases.items():
    for lat in (34.6, 0.0):
        g = np.asarray(climet.et0.Thornthwaite(t, lat=lat, axis=0,
                                               start_year=2000, start_month=1)).ravel()
        pa, I, lam, Nm = fao56(t, lat)
        print(f'--- {name} lat={lat} I={I:.4f} lam={lam:.4f}')
        print('  gma  :', g)
        print('  fao56:', pa)
        print('  ratio:', g / pa)

# 昼长因子检验：把 Nm 换成常数 N（年均昼长）再比
print()
print('=== 昼长口径检验（取 7 月）===')
t = cases['mild']
phi = math.radians(34.6)
doy = np.arange(1, 366)
delta = 0.409 * np.sin(2 * np.pi * doy / 365 - 1.39)
ws = np.arccos(np.clip(-np.tan(phi) * np.tan(delta), -1, 1))
N = 24 / np.pi * ws
I = np.sum((np.maximum(t, 0) / 5) ** 1.514)
lam = 1 + math.sin(math.radians(34.6) / 4)
g = np.asarray(climet.et0.Thornthwaite(t, lat=34.6, axis=0,
                                       start_year=2000, start_month=1)).ravel()
print('gma 7月:', g[6])
for label, nval in (('N(7/15)=%.4f' % N[196], N[196]),
                    ('N(均值)=%.4f' % N.mean(), N.mean()),
                    ('N(12h)', 12.0)):
    a = 6.75e-7 * I ** 3
    pet = a * (10 * t[6] / I) ** 10 * (nval / lam)
    print(f'  FAO56 with {label}: {pet:.4f}')
print('  常数1.6变体, N(7/15):', 1.6 * (10 * t[6] / I) ** 10 * (N[196] / lam))
