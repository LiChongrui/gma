# -*- coding: utf-8 -*-
"""探针5：Thornthwaite / Hargreaves 与标准公式逐月核对。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import math

np.set_printoptions(precision=4, suppress=True)
MID = np.array([15, 46, 74, 105, 135, 166, 196, 227, 258, 288, 319, 349])
DAYS = np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31])

def daylengths(lat):
    phi = math.radians(lat)
    doy = np.arange(1, 366)
    delta = 0.409 * np.sin(2 * np.pi * doy / 365 - 1.39)
    ws = np.arccos(np.clip(-np.tan(phi) * np.tan(delta), -1, 1))
    return 24 / np.pi * ws

def thorn_std(t, lat):
    N = daylengths(lat)[MID - 1]
    I = np.sum((np.maximum(t, 0) / 5) ** 1.514)
    a = 6.75e-7 * I ** 3 - 7.71e-5 * I ** 2 + 1.792e-2 * I + 0.49239
    pet = 16 * (10 * np.maximum(t, 0) / I) ** a * (N / 12) * (DAYS / 30)
    pet = np.where(t > 0, pet, 0.0)
    return pet, I, a

cases = {
    'mild': np.array([2., 4., 8., 12., 16., 20., 22., 21., 17., 12., 6., 3.]),
    'warm': np.array([5., 8., 12., 17., 21., 25., 27., 26., 21., 15., 9., 5.]),
    'hot':  np.array([12., 14., 18., 23., 27., 31., 33., 32., 28., 22., 16., 12.]),
}
for name, t in cases.items():
    lat = 34.6
    g = np.asarray(climet.et0.Thornthwaite(t, lat=lat, axis=0, start_year=2000, start_month=1)).ravel()
    s, I, a = thorn_std(t, lat)
    print(f'--- {name} lat={lat}  I={I:.4f} a={a:.4f}')
    print('  gma  :', g)
    print('  std  :', s)
    print('  ratio:', g / np.where(s > 0, s, np.nan))
    # 尝试去掉 days/30
    N = daylengths(lat)[MID - 1]
    v2 = 16 * (10 * np.maximum(t, 0) / I) ** a * (N / 12)
    print('  std(no days/30):', v2, ' ratio:', g / np.where(v2 > 0, v2, np.nan))
    # 尝试 a 用 6.75e-7 I^3
    a2 = 6.75e-7 * I ** 3
    v3 = a2 * (10 * np.maximum(t, 0) / I) ** 10 * (N / 12)
    print('  a=6.75e-7I^3, exp10:', v3)

print()
print('=== Hargreaves 核对 ===')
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
# Hargreaves: 0.0023 (Tmean+17.8) (Tmax-Tmin)^0.408 Ra  —— Ra 单位 MJ/m2/day
hg = 0.0023 * (tmean + 17.8) * (tmax - tmin) ** 0.408 * Ra[MID - 1]
print('std Hargreaves (Ra MJ/m2/d):', hg)
print('gma Hargreaves            :', np.asarray(climet.et0.Hargreaves(
    tmax, tmin, lat=lat, axis=0, start_year=2000, start_day_of_year=1)).ravel())
# 若 Ra 用 cm 或 MJ/m2/min
hg2 = 0.0023 * (tmean + 17.8) * (tmax - tmin) ** 0.408 * Ra[MID - 1] / 2.45
print('std /2.45                 :', hg2)
