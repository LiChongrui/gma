# -*- coding: utf-8 -*-
"""第六阶段：其余 climet 函数的实现核对汇总（用于确定"差异/无差异"）。"""
import sys, os
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import csv

SEP = '=' * 78
DATA = r'D:\github\gma\.vuepress\public\data'
with open(os.path.join(DATA, 'monthly_ERA5_1991-2020.csv'), newline='', encoding='utf-8') as f:
    mrows = list(csv.DictReader(f))
pr = np.array([float(r['pr']) for r in mrows])
et0 = np.array([float(r['et0_fao']) for r in mrows])
dates = [r['date'] for r in mrows]
d = np.genfromtxt(os.path.join(DATA, 'daily_ERA5_1991-2020.csv'),
                   delimiter=',', names=True, dtype=None, encoding='utf-8')
n = 365
lat = 43.8256

print(SEP); print('A. Thornthwaite(1948) 核对'); print(SEP)
dm = []
for y in range(1991, 2021):
    for m in range(1, 13):
        sel = [r for r in mrows if r['date'][:4] == str(y) and int(r['date'][5:7]) == m]
        dm.append(np.mean([float(r['tmean']) for r in sel]))
dm = np.array(dm)
pet = np.asarray(climet.et0.Thornthwaite(dm, axis=0)).ravel()
Tm = np.maximum(dm, 0.0)
I = np.sum((Tm / 5.0) ** 1.514)
a = (6.75e-7) * I ** 3.27 + 0.76
N = np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31] * 30)[:len(dm)]
pet_std = 1.6 * (12.0 / 12.0) * (N / 30.0) * (10.0 * Tm / I) ** a
print('  标准式(昼长取12h) 比值: min %.4f max %.4f mean %.4f'
      % ((pet / pet_std).min(), (pet / pet_std).max(), (pet / pet_std).mean()))
# 用真实昼长
days = np.arange(1, 366)
dl = np.asarray(climet.astronomy.day_light_hours(days, lat)).ravel()
print('  day_light_hours 年均值 %.3f h, 夏日 %.3f h, 冬日 %.3f h'
      % (dl.mean(), dl[171], dl[355]))
ratio = pet / pet_std
mons = np.array([int(x[5:7]) for x in dates])
print('  逐月比值:', np.round([ratio[mons == m].mean() for m in range(1, 13)], 4))
print('  gma 30 年年均 %.1f mm/yr ; ERA5 FAO-56 ET0 %.1f mm/yr'
      % (pet.sum() / 30, et0.sum() / 30))
# 用日数据算月均温再算月 PET，比较
dm2 = []
for y in range(1991, 2021):
    for m in range(1, 13):
        sel = [r for r in d if r['date'][:4] == str(y) and int(r['date'][5:7]) == m]
        dm2.append(np.mean([float(r['tmean']) for r in sel]))
dm2 = np.array(dm2)
pet2 = np.asarray(climet.et0.Thornthwaite(dm2, axis=0)).ravel()
print('  用 daily CSV 的 tmean 重算: 比值 min %.4f max %.4f mean %.4f'
      % ((pet2 / pet_std).min(), (pet2 / pet_std).max(), (pet2 / pet_std).mean()))

print(SEP); print('B. PenmanMonteith 与 FAO-56 Eq.6 对照'); print(SEP)
tmax, tmin = d['tmax'][:n], d['tmin'][:n]
prs, win, rhu, ssh = d['pres'][:n], d['wind'][:n], d['rh'][:n], d['ssh'][:n]
days = np.arange(1, n + 1)
pm = np.asarray(climet.et0.PenmanMonteith(prs, win, tmax, tmin, rhu, ssh,
                                          lat, days, 836.0)).ravel()
era = d['et0_fao'][:n]
print('  gma PM 均值 %.4f ; ERA5 官方 FAO-56 ET0 均值 %.4f ; 比值 %.4f ; 相关 %.4f'
      % (pm.mean(), era.mean(), pm.mean() / era.mean(), np.corrcoef(pm, era)[0, 1]))
print('  逐日差: mean %.4f  std %.4f' % ((pm - era).mean(), (pm - era).std()))
# 用 FAO-56 手算
Gsc = 0.0820
phi = np.radians(lat); elev = 836.0
P = prs * 10.0                                     # hPa -> kPa
Tmean = (tmax + tmin) / 2.0
es = 0.6108 * np.exp(17.27 * Tmean / (Tmean + 237.3))
ea = rhu / 100.0 * es
delta = 4098 * es / (Tmean + 237.3) ** 2
P_atm = P * (101.3 * (293 - 0.0065 * elev) / (293 + Tmean - 0.0065 * elev))
gamma = 0.000665 * P_atm
rn = (1 - 0.25) * (d['srad'][:n] * 0.0036)   # 近似: 用 srad MJ/m2/d
ra = np.asarray(climet.astronomy.solar_radiation_flux_oa(days, lat)).ravel()
u2 = win
et0_fao = (0.408 * (rn - 0) + gamma * (900 / (Tmean + 273) * u2) * (es - ea)) / \
          (delta + gamma * (1 + 0.34 * u2))
print('  FAO-56 手算(用 ERA5 srad) 均值 %.4f ; 与 gma PM 相关 %.4f'
      % (et0_fao.mean(), np.corrcoef(et0_fao, pm)[0, 1]))

print(SEP); print('C. SPI / SPEI / SWAP / CWDI / PAP / PCI / RMI'); print(SEP)
spi = np.asarray(climet.index.SPI(pr, axis=0)).ravel()
print('  SPI  mean %.6f  std %.6f  nan %d  min %.3f max %.3f'
      % (np.nanmean(spi), np.nanstd(spi), np.isnan(spi).sum(), np.nanmin(spi), np.nanmax(spi)))
sp = np.asarray(climet.index.SPEI(pr, et0, axis=0)).ravel()
print('  SPEI mean %.6f  std %.6f  nan %d' % (np.nanmean(sp), np.nanstd(sp), np.isnan(sp).sum()))
swap = np.asarray(climet.index.SWAP(pr, axis=0)).ravel()
print('  SWAP  nan %d (前 %d 个) 有效段 mean %.4f std %.4f'
      % (np.isnan(swap).sum(), np.isnan(swap).sum(), np.nanmean(swap), np.nanstd(swap)))
cwdi = np.asarray(climet.index.CWDI(pr, et0, axis=0)).ravel()
print('  CWDI  nan %d  有效段 mean %.4f' % (np.isnan(cwdi).sum(), np.nanmean(cwdi)))
pap = np.asarray(climet.index.PAP(pr, axis=0)).ravel()
yrs = np.array([int(x[:4]) for x in dates]); mons = np.array([int(x[5:7]) for x in dates])
mm = np.array([pr[mons == m].mean() for m in range(1, 13)])
print('  PAP   max|gma - (P-P̄)/P̄| = %.3e' % np.abs(pap - (pr - mm[mons - 1]) / mm[mons - 1]).max())
pci = np.asarray(climet.index.PCI(pr, axis=0)).ravel()
pe = np.array([(pr[yrs == y] ** 2).sum() / pr[yrs == y].sum() ** 2 for y in np.unique(yrs)])
print('  PCI   max|gma - ΣP²/(ΣP)²| = %.3e' % np.abs(pci - pe).max())
rmi = np.asarray(climet.index.RMI(pr, et0, axis=0)).ravel()
print('  RMI   max|gma - (P-ET0)/ET0| = %.3e' % np.abs(rmi - (pr - et0) / et0).max())

print(SEP); print('D. MannKendall 结构'); print(SEP)
mk = climet.diagnosis.MannKendall(pr, axis=0)
print('  字段:', mk._fields)
for f in mk._fields:
    v = getattr(mk, f)
    if isinstance(v, np.ndarray):
        print('   ', f, 'shape', v.shape, 'first', np.round(v[:3], 4), 'last', np.round(v[-3:], 4))
    else:
        print('   ', f, '=', v)
# 手算 MK
nn = len(pr)
S = 0
for i in range(nn - 1):
    for j in range(i + 1, nn):
        S += np.sign(pr[j] - pr[i])
varS = nn * (nn - 1) * (2 * nn + 5) / 18.0
Z = (S - 1) / np.sqrt(varS) if S > 0 else (0 if S == 0 else (S + 1) / np.sqrt(varS))
print('  手算 S=%.0f  Var(S)=%.4f  Z=%.9f' % (S, varS, Z))
uf = []
sgn = 0
for i in range(nn):
    sgn += np.sum(np.sign(pr[i + 1:] - pr[i]))
    uf.append(sgn)
uf = np.array(uf)
print('  手算 UF 序列末值 %.6f ; gma UFk 末值 %.6f'
      % (uf[-1], np.asarray(mk.UFk).ravel()[-1]))
ub = uf - np.arange(1, nn + 1) * (2 * nn + 5) / 2.0
print('  手算 UB 序列末值 %.6f ; gma UBk 末值 %.6f'
      % (ub[-1], np.asarray(mk.UBk).ravel()[-1]))
if hasattr(mk, 'p_value'):
    print('  p_value =', mk.p_value)
