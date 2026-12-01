# -*- coding: utf-8 -*-
"""第九阶段：Thornthwaite 有效指数 a 反解。"""
import sys, os, csv
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np

SEP = '=' * 78
DATA = r'D:\github\gma\.vuepress\public\data'
rows = list(csv.DictReader(open(os.path.join(DATA, 'monthly_ERA5_1991-2020.csv'),
                                newline='', encoding='utf-8')))
tm = np.array([float(r['tmean']) for r in rows])
lat = 43.8256
pet = np.asarray(climet.et0.Thornthwaite(tm, lat=lat, axis=0,
                                          start_year=1991, start_month=1)).ravel()
P = pet.reshape(30, 12)
Traw = tm.reshape(30, 12)
Tm = np.maximum(Traw, 0.0)
N = np.tile(np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], float), (30, 1))
I = np.sum((Tm / 5.0) ** 1.514, axis=1)

print(SEP); print('A. 逐月反解有效指数 a_eff（假设 L=12）'); print(SEP)
base = 16.0 * (12.0 / 12.0) * (N / 30.0)
with np.errstate(divide='ignore', invalid='ignore'):
    ratio = P / base                                  # = (10Tm/I)^a
    a_eff = np.log(ratio) / np.log(10.0 * Tm / I[:, None])
m = (P > 0) & np.isfinite(a_eff)
print('  a_eff 按月均值:', np.round([np.nanmean(a_eff[:, j][m[:, j]]) for j in range(12)], 4))
print('  a_eff 按年均值:', np.round([np.nanmean(a_eff[i][m[i]]) for i in range(30)], 4)[:6], '...')
print('  a_eff 全局: mean %.4f  min %.4f  max %.4f'
      % (a_eff[m].mean(), a_eff[m].min(), a_eff[m].max()))
a48 = 6.75e-7 * I ** 3.27 + 0.76
a57 = 6.75e-7 * I ** 3 - 7.71e-5 * I ** 2 + 1.792e-2 * I + 0.49239
print('  参照 a48 逐年:', np.round(a48[:6], 4), ' a57 逐年:', np.round(a57[:6], 4))
# 线性相关
for lbl, av in (('a48', a48), ('a57', a57)):
    c = np.corrcoef(a_eff[m].ravel(), np.repeat(av, 12)[m.ravel()])[0, 1]
    print('  a_eff 与 %s 的相关系数 %.4f' % (lbl, c))

print(SEP); print('B. 假设 L 为昼长再反解 a'); print(SEP)
drows = list(csv.DictReader(open(os.path.join(DATA, 'daily_ERA5_1991-2020.csv'),
                                  newline='', encoding='utf-8')))
days = np.arange(1, 366)
dl = np.asarray(climet.astronomy.day_light_hours(days, lat)).ravel()
# 每月平均昼长（按该月所含日期）
mm = np.array([int(r['date'][5:7]) for r in rows])
yr = np.array([int(r['date'][:4]) for r in rows])
dmm = np.array([int(r['date'][5:7]) for r in drows])
dyr = np.array([int(r['date'][:4]) for r in drows])
Lmap = np.zeros((30, 12))
for i in range(30):
    for j in range(12):
        sel = (dyr == yr[i]) & (dmm == j + 1)
        Lmap[i, j] = dl[sel].mean() if sel.any() else 12.0
print('  逐月平均昼长 (1991):', np.round(Lmap[0], 3))
baseL = 16.0 * (Lmap / 12.0) * (N / 30.0)
with np.errstate(divide='ignore', invalid='ignore'):
    ratioL = P / baseL
    a_effL = np.log(ratioL) / np.log(10.0 * Tm / I[:, None])
mL = (P > 0) & np.isfinite(a_effL)
print('  a_effL 按月均值:', np.round([np.nanmean(a_effL[:, j][mL[:, j]]) for j in range(12)], 4))
print('  a_effL 全局 mean %.4f min %.4f max %.4f'
      % (a_effL[mL].mean(), a_effL[mL].min(), a_effL[mL].max()))

print(SEP); print('C. 试算：I 用全序列 30 年 vs 逐年'); print(SEP)
I_all = np.sum((Tm / 5.0) ** 1.514)
print('  I 全序列 = %.3f ; 逐年 min %.3f max %.3f' % (I_all, I.min(), I.max()))
# 若 gma 用 I = 逐年但 (10Tm/I) 中 I 用别的
for lbl, a in (('a48', a48), ('a57', a57)):
    for Llbl, Lm_ in (('L=12', np.full((30, 12), 12.0)), ('L=昼长', Lmap)):
        est = 16.0 * ((10.0 * Tm) / I[:, None]) ** a[:, None] * (Lm_ / 12.0) * (N / 30.0)
        r = P / est
        mm_ = (P > 0) & np.isfinite(r)
        print('  %s + %s : 比值 min %.4f max %.4f mean %.4f'
              % (lbl, Llbl, r[mm_].min(), r[mm_].max(), r[mm_].mean()))
