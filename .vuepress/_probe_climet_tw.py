# -*- coding: utf-8 -*-
"""探针4：反推 Thornthwaite 实现 + 摸清 index / diagnosis 函数行为。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import math

np.set_printoptions(precision=4, suppress=True)

print('=== Thornthwaite 单点反推 ===')
for lat in (0.0, 34.6, -20.0):
    for t in (5.0, 10.0, 15.0, 20.0, 25.0, 30.0):
        v = float(climet.et0.Thornthwaite(np.array([t]), lat=lat, axis=0,
                                          start_year=2000, start_month=1).ravel()[0])
        print(f'lat={lat:6.1f} T={t:5.1f} -> PET={v:10.4f}')

print()
print('=== FAO-56 Thornthwaite 候选公式对比 ===')
def fao56_thornthwaite(tmean_m, lat, year=2000):
    # 12 个月的平均昼长（用该年每月 15 日的 δ）
    doy = np.arange(1, 366)
    phi = math.radians(lat)
    delta = 0.409 * np.sin(2 * np.pi * doy / 365 - 1.39)
    ws = np.arccos(np.clip(-np.tan(phi) * np.tan(delta), -1, 1))
    N = 24 / np.pi * ws
    # 每月取当月中旬
    mid = np.array([15, 46, 74, 105, 135, 166, 196, 227, 258, 288, 319, 349])
    Nm = N[mid - 1]
    I = np.sum((np.maximum(tmean_m, 0) / 5) ** 1.514)
    lam = 1 + math.sin(math.radians(lat) / 4)
    a = 6.75e-7 * I ** 3
    pet_a = a * (10 * tmean_m / I) ** 10 * (Nm / lam)
    pet_16 = 1.6 * (10 * tmean_m / I) ** 10 * (Nm / lam)
    return pet_a, pet_16, I, lam

t = np.array([5., 10., 15., 20., 25., 30.])
pa, p16, I, lam = fao56_thornthwaite(t, 34.6)
print('I =', I, 'lambda =', lam)
print('tmean :', t)
print('a  variant:', pa)
print('1.6variant:', p16)
print('gma       :', np.asarray(climet.et0.Thornthwaite(t, lat=34.6, axis=0,
                                                    start_year=2000, start_month=1)).ravel())

print()
print('=== index 函数签名行为 ===')
import inspect
for nm in ('SPI', 'SPEI', 'SWAP', 'CWDI', 'PAP', 'PCI', 'RMI'):
    f = getattr(climet.index, nm)
    print(nm, inspect.signature(f))
