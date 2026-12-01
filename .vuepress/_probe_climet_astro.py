# -*- coding: utf-8 -*-
"""探针：核对 climet 各函数与 FAO-56 / 文献公式的一致性（用于撰写文档公式）。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import math

np.set_printoptions(precision=6, suppress=True)

print('========== astronomy ==========')
for day in (1, 80, 172, 355):
    d = climet.astronomy.declination(day)
    dr = climet.astronomy.earth_sun_relative_distance(day)
    print(f'day={day:3d} decl={d} dr={dr}')

lat = 43.8256
for day in (1, 80, 172, 355):
    ra = climet.astronomy.solar_radiation_flux_oa(day, lat)
    ws = climet.astronomy.time_angle(day, lat)
    dl = climet.astronomy.day_light_hours(day, lat)
    print(f'day={day:3d} Ra={ra} time_angle={ws} daylight={dl}')

# FAO-56 手算对照
for day in (1, 80, 172, 355):
    J = 2 * math.pi / 365 * day
    delta = 0.409 * math.sin(J - 1.39)
    dr = 1 + 0.033 * math.cos(J)
    phi = math.radians(lat)
    ws = math.acos(max(-1, min(1, -math.tan(phi) * math.tan(delta))))
    ra = (24 * 60 / math.pi) * 0.0820 * dr * (ws * math.sin(phi) * math.sin(delta)
                                               + math.cos(phi) * math.cos(delta) * math.sin(ws))
    print(f'FAO56 day={day:3d} decl={delta} dr={dr} ws={ws} Ra={ra} daylight={(24/math.pi)*ws}')

print()
print('========== array 形式 ==========')
days = np.arange(1, 366)
print('declination shape:', climet.astronomy.declination(days).shape)
print('Ra shape:', climet.astronomy.solar_radiation_flux_oa(days, lat).shape)
print('Ra 2D shape:', climet.astronomy.solar_radiation_flux_oa(days, np.array([30.0, 40.0])).shape)
