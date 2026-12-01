# -*- coding: utf-8 -*-
"""第十阶段：Thornthwaite 受控输入反解（最干净）。"""
import sys, os, csv
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np

SEP = '=' * 78
lat0 = 0.0

print(SEP); print('A. 赤道 + 恒定温度 12 个月（I 已知，a 可解析反解）'); print(SEP)
for T in (5.0, 10.0, 15.0, 20.0, 25.0):
    tm = np.array([T] * 12)
    out = np.asarray(climet.et0.Thornthwaite(tm, lat=lat0, axis=0,
                                              start_year=2000, start_month=1)).ravel()
    I = np.sum((np.maximum(tm, 0) / 5.0) ** 1.514)
    a48 = 6.75e-7 * I ** 3.27 + 0.76
    a57 = 6.75e-7 * I ** 3 - 7.71e-5 * I ** 2 + 1.792e-2 * I + 0.49239
    print('  T=%5.1f  I=%8.4f  a48=%.4f a57=%.4f' % (T, I, a48, a57))
    print('     gma 输出:', np.round(out, 4))
    # 反解：out = C * (10T/I)^a * (L/12) * (N/30)  => 赤道 L=12
    Nm = np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], float)
    with np.errstate(divide='ignore', invalid='ignore'):
        a_eff = np.log(out / (16.0 * (Nm / 30.0))) / np.log(10.0 * T / I)
    print('     反解 a_eff (假设 C=16, L=12):', np.round(a_eff, 5))
    with np.errstate(divide='ignore', invalid='ignore'):
        a_eff1 = np.log(out / (1.6 * (Nm / 30.0))) / np.log(10.0 * T / I)
    print('     反解 a_eff (假设 C=1.6, L=12):', np.round(a_eff1, 5))
    with np.errstate(divide='ignore', invalid='ignore'):
        a_eff2 = np.log(out / (10.0 * (Nm / 30.0))) / np.log(10.0 * T / I)
    print('     反解 a_eff (假设 C=10,  L=12):', np.round(a_eff2, 5))
    print()

print(SEP); print('B. 纬度影响：固定温度，改变纬度看输出'); print(SEP)
tm = np.array([15.0] * 12)
for la in (0.0, 20.0, 40.0, 60.0):
    out = np.asarray(climet.et0.Thornthwaite(tm, lat=la, axis=0,
                                              start_year=2000, start_month=1)).ravel()
    print('  lat=%5.1f :' % la, np.round(out, 4))
print('  -> 若随纬度变化说明用了真实昼长 L；若不变说明 L 固定 12')

print(SEP); print('C. 赤道真实 ERA5 数据的 1991 年逐月'); print(SEP)
DATA = r'D:\github\gma\.vuepress\public\data'
rows = list(csv.DictReader(open(os.path.join(DATA, 'monthly_ERA5_1991-2020.csv'),
                                newline='', encoding='utf-8')))
tm1 = np.array([float(r['tmean']) for r in rows[:12]])
out = np.asarray(climet.et0.Thornthwaite(tm1, lat=43.8256, axis=0,
                                          start_year=1991, start_month=1)).ravel()
print('  tmean:', np.round(tm1, 2))
print('  gma :', np.round(out, 3))
I = np.sum((np.maximum(tm1, 0) / 5.0) ** 1.514)
Nm = np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], float)
for lbl, a in (('a48', 6.75e-7 * I ** 3.27 + 0.76),
               ('a57', 6.75e-7 * I ** 3 - 7.71e-5 * I ** 2 + 1.792e-2 * I + 0.49239)):
    with np.errstate(divide='ignore', invalid='ignore'):
        Lsol = 12.0 * out / (16.0 * ((10.0 * np.maximum(tm1, 0)) / I) ** a * (Nm / 30.0))
    print('  %s 反解 L: %s' % (lbl, np.round(Lsol, 3)))
# gma 逐月昼长
days = np.arange(1, 366)
dl = np.asarray(climet.astronomy.day_light_hours(days, 43.8256)).ravel()
doy_mid = np.array([15, 46, 74, 105, 135, 166, 196, 227, 258, 288, 319, 349])
print('  gma day_light_hours 月中值:', np.round(dl[doy_mid - 1], 3))
