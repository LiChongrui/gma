# -*- coding: utf-8 -*-
"""探针2：反推 gma earth_sun_relative_distance 的具体表达式，并验证 Ra 内部一致性。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import math

days = np.arange(1, 366)
dr = np.asarray(climet.astronomy.earth_sun_relative_distance(days)).ravel()
print('dr len', dr.shape, 'min', dr.min(), 'max', dr.max())
print('first 5', dr[:5])
print('argmax day', days[np.argmax(dr)], 'argmin day', days[np.argmin(dr)])

# 拟合 dr = C + A*cos(2*pi*J/365) + B*sin(2*pi*J/365)
J = days.astype(float)
basis = np.column_stack([np.ones_like(J), np.cos(2 * np.pi * J / 365), np.sin(2 * np.pi * J / 365)])
coef, *_ = np.linalg.lstsq(basis, dr, rcond=None)
print('fit C,A,B =', coef)
resid = dr - basis @ coef
print('max resid', np.abs(resid).max())
C, A, B = coef
amp = math.hypot(A, B)
phi = math.degrees(math.atan2(B, A))
print(f'amplitude={amp:.6f} phase(deg)={phi:.4f}')
print('implied: dr = 1 + 0.033*cos(2*pi*(J - {0:.3f})/365)'.format(phi / 360 * 365))

# FAO-56 教科书式：dr = 1 + 0.033*cos(2*pi*J/365)
ref = 1 + 0.033 * np.cos(2 * np.pi * J / 365)
print('gma vs FAO56-ref  maxdiff:', np.abs(dr - ref).max())
print('gma vs 1-0.033*cos ref maxdiff:', np.abs(dr - (1 - 0.033 * np.cos(2 * np.pi * J / 365))).max())
for shift in range(0, 366, 30):
    r = 1 + 0.033 * np.cos(2 * np.pi * (J - shift) / 365)
    print(f'  shift={shift:3d} maxdiff={np.abs(dr - r).max():.6f}')

# 找出最佳 shift
best = min(range(365), key=lambda s: np.abs(dr - (1 + 0.033 * np.cos(2 * np.pi * (J - s) / 365))).max())
print('best integer shift:', best, 'maxdiff:',
      np.abs(dr - (1 + 0.033 * np.cos(2 * np.pi * (J - best) / 365))).max())

# Ra 内部一致性：用 gma 自己的 dr 反算 Ra 是否吻合
lat = 43.8256
phi = math.radians(lat)
for day in (1, 80, 172, 355):
    delta = 0.409 * math.sin(2 * math.pi * day / 365 - 1.39)
    ws = math.acos(max(-1, min(1, -math.tan(phi) * math.tan(delta))))
    ra_gma = float(climet.astronomy.solar_radiation_flux_oa(day, lat).ravel()[0])
    dr_fao = 1 + 0.033 * math.cos(2 * math.pi * day / 365)
    dr_gma = float(climet.astronomy.earth_sun_relative_distance(day).ravel()[0])
    ra_fao = (24 * 60 / math.pi) * 0.0820 * dr_fao * (ws * math.sin(phi) * math.sin(delta)
                                                     + math.cos(phi) * math.cos(delta) * math.sin(ws))
    ra_gdr = (24 * 60 / math.pi) * 0.0820 * dr_gma * (ws * math.sin(phi) * math.sin(delta)
                                                      + math.cos(phi) * math.cos(delta) * math.sin(ws))
    print(f'day={day:3d} Ra_gma={ra_gma:.6f} Ra_FAO(dr_fao)={ra_fao:.6f} Ra(dr_gma)={ra_gdr:.6f}')
