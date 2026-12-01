# -*- coding: utf-8 -*-
"""复核文档中剩余的数值断言：
   1) PenmanMonteith 与 ERA5 官方 FAO-56 ET0 的相关系数与平均偏差
   2) Thornthwaite 的 I 口径（多年平均 vs 逐年）带来的 PET 差异量级
"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import csv

DATA = r'D:\github\gma\.vuepress\public\data'

# ---------------- 1) PM vs ERA5 官方 ET0 ----------------
rows = list(csv.DictReader(open(DATA + r'\daily_ERA5_1991-2020.csv',
                                 newline='', encoding='utf-8')))
prs = np.array([float(r['pres']) for r in rows])
win = np.array([float(r['wind']) for r in rows])
tmax = np.array([float(r['tmax']) for r in rows])
tmin = np.array([float(r['tmin']) for r in rows])
rhu = np.array([float(r['rh']) for r in rows])
ssh = np.array([float(r['ssh']) for r in rows])
et0_era5 = np.array([float(r['et0_fao']) for r in rows])
import datetime
doy = np.array([datetime.date(int(r['date'][:4]), int(r['date'][5:7]),
                               int(r['date'][8:10])).timetuple().tm_yday for r in rows])

et0_gma = np.asarray(climet.et0.PenmanMonteith(prs, win, tmax, tmin, rhu, ssh,
                                                43.8256, doy, 836.0)).ravel()
r = np.corrcoef(et0_gma, et0_era5)[0, 1]
bias = (et0_gma - et0_era5).mean() / et0_era5.mean() * 100
print('=' * 70)
print('1) PenmanMonteith (gma) vs ERA5 官方 FAO-56 ET0')
print('=' * 70)
print('  相关系数 = %.4f' % r)
print('  平均偏差 = %+.2f %%  (相对 ERA5 均值)' % bias)
print('  gma   年均 = %.1f mm/yr' % (et0_gma.sum() / 30))
print('  ERA5  年均 = %.1f mm/yr' % (et0_era5.sum() / 30))

# ---------------- 2) Thornthwaite 的 I 口径 ----------------
mrows = list(csv.DictReader(open(DATA + r'\monthly_ERA5_1991-2020.csv',
                                  newline='', encoding='utf-8')))
tem = np.array([float(r['tmean']) for r in mrows])
et0_m = np.array([float(r['et0_fao']) for r in mrows])
lat = 43.8256

pet_gma = np.asarray(climet.et0.Thornthwaite(tem, lat=lat, axis=0,
                                              start_year=1991, start_month=1)).ravel()
T = tem.reshape(30, 12).copy()
T[T < 0] = 0.0

# 多年同月平均口径（= gma 的做法）
I_long = np.nansum((T.mean(axis=0) / 5.0) ** 1.514, axis=0)
# 逐年口径
I_year = np.sum((T / 5.0) ** 1.514, axis=1)


def a_of(I):
    return 6.75e-7 * I ** 3 - 7.71e-5 * I ** 2 + 1.792e-2 * I + 0.49239


# 逐年 I 的 PET（其余结构与 gma 相同：L 用月内逐日均值，N 用真实天数）
import pandas as pd
def dl_month_mean(year):
    dl = np.asarray(climet.astronomy.day_light_hours(np.arange(1, 366), lat)).ravel()
    d = pd.Timestamp('%d-01-01' % year)
    days = pd.date_range(d, periods=366, freq='D')
    out = []
    for m in range(1, 13):
        dm = days[days.month == m]
        doy = np.minimum(dm.dayofyear.values, 365)     # 闰年 12-31 用第 365 天
        out.append(dl[doy - 1].mean() / 12.0)
    return np.array(out)


pet_year = np.zeros((30, 12))
for y in range(30):
    a = a_of(I_year[y])
    md = np.array([31, 29 if (1991 + y) % 4 == 0 and ((1991 + y) % 100 != 0 or (1991 + y) % 400 == 0) else 28,
                   31, 30, 31, 30, 31, 31, 30, 31, 30, 31]) / 30.0
    L = dl_month_mean(1991 + y)
    pet_year[y] = 16 * md * L * ((10.0 * T[y] / I_year[y]) ** a)

ratio = pet_gma.reshape(30, 12) / pet_year
print()
print('=' * 70)
print('2) Thornthwaite：热指数 I 的口径影响')
print('=' * 70)
print('  I (多年同月平均口径) = %.4f   a = %.6f' % (I_long, a_of(I_long)))
print('  I (逐年口径) = %.4f ~ %.4f   a = %.6f ~ %.6f'
      % (I_year.min(), I_year.max(), a_of(I_year).min(), a_of(I_year).max()))
print('  逐月 PET 比值 (gma/逐年) : min %.4f  max %.4f  mean %.4f'
      % (ratio.min(), ratio.max(), ratio.mean()))
print('  30 年平均 PET : gma(多年平均 I) %.1f mm/yr   逐年 I %.1f mm/yr   差 %.2f %%'
      % (pet_gma.reshape(30, 12).sum(axis=1).mean(),
         pet_year.sum(axis=1).mean(),
         (pet_gma.reshape(30, 12).sum(axis=1).mean() / pet_year.sum(axis=1).mean() - 1) * 100))
print('  ERA5 FAO-56 ET0 : %.1f mm/yr' % (et0_m.reshape(30, 12).sum(axis=1).mean()))
