# -*- coding: utf-8 -*-
"""探针9：定论 Hargreaves 系数（纬度扫描 + 极端输入）。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import math

np.set_printoptions(precision=6, suppress=True)

def ra_of(lat, doy):
    phi = math.radians(lat)
    d = np.arange(1, 367)
    delta = 0.409 * np.sin(2 * np.pi * d / 365 - 1.39)
    ws = np.arccos(np.clip(-np.tan(phi) * np.tan(delta), -1, 1))
    ra = (24 * 60 / math.pi) * 0.0820 * (1 + 0.033 * np.cos(2 * np.pi * d / 365)) * (
        ws * np.sin(phi) * np.sin(delta) + np.cos(phi) * np.cos(delta) * np.sin(ws))
    return ra[doy - 1]

print('--- 纬度扫描（单日 200  doy, tmax=30, tmin=20）---')
for lat in (0.0, 15.0, 30.0, 43.8256, 60.0):
    tmax, tmin = np.array([30.0]), np.array([20.0])
    g = float(climet.et0.Hargreaves(tmax, tmin, lat=lat, axis=0,
                                    start_year=2000, start_day_of_year=200).ravel()[0])
    ra = float(ra_of(lat, 200))
    core = (25.0 + 17.8) * (10.0 ** 0.408)
    print(f'  lat={lat:7.3f} gma={g:.6f} Ra={ra:.4f} K={g/(core*ra):.8f} '
          f'K/0.0023={g/(core*ra)/0.0023:.5f} gma/(0.0023*core*Ra)={g/(0.0023*core*ra):.5f}')

print('\n--- 温度扫描（lat=43.8256, doy=200）---')
for tmax, tmin in ((30., 20.), (25., 15.), (20., 10.), (35., 25.), (10., 0.)):
    g = float(climet.et0.Hargreaves(np.array([tmax]), np.array([tmin]), lat=43.8256,
                                    axis=0, start_year=2000, start_day_of_year=200).ravel()[0])
    ra = float(ra_of(43.8256, 200))
    tm = (tmax + tmin) / 2
    std = 0.0023 * (tm + 17.8) * (tmax - tmin) ** 0.408 * ra
    print(f'  tmax={tmax} tmin={tmin}: gma={g:.6f} FAO={std:.6f} ratio={g/std:.5f}')

print('\n--- TMean 参数显式传入 ---')
g = climet.et0.Hargreaves(np.array([30.0]), np.array([20.0]), lat=43.8256, TMean=25.0,
                          axis=0, start_year=2000, start_day_of_year=200)
print('  with TMean=25:', np.asarray(g).ravel())

print('\n--- 均匀递减序列（是否按日序列处理）---')
tmax = np.arange(30., 30. - 40, -1.)
tmin = tmax - 10.
g = np.asarray(climet.et0.Hargreaves(tmax, tmin, lat=43.8256, axis=0,
                                      start_year=2000, start_day_of_year=200)).ravel()
for i in (0, 1, 10, 20, 39):
    doy = 200 + i
    ra = float(ra_of(43.8256, doy))
    tm = (tmax[i] + tmin[i]) / 2
    std = 0.0023 * (tm + 17.8) * (tmax[i] - tmin[i]) ** 0.408 * ra
    print(f'  i={i} doy={doy}: gma={g[i]:.6f} FAO={std:.6f} ratio={g[i]/std:.5f}')
