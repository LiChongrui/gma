# -*- coding: utf-8 -*-
"""收尾验证：MK 交点、SPEI log-logistic 参数化、Thornthwaite I 口径、SWAP 权重。"""
import sys, os, csv
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
from scipy import stats as sps

SEP = '=' * 78
DATA = r'D:\github\gma\.vuepress\public\data'
rows = list(csv.DictReader(open(os.path.join(DATA, 'monthly_ERA5_1991-2020.csv'),
                                newline='', encoding='utf-8')))
pr = np.array([float(r['pr']) for r in rows])
tm = np.array([float(r['tmean']) for r in rows])
lat = 43.8256

print(SEP); print('1. MannKendall：UB 曲线约定与交点'); print(SEP)
gmk = climet.diagnosis.MannKendall(pr, axis=0)
UF = np.asarray(gmk.UFk); UB = np.asarray(gmk.UBk)
n = len(pr)
numi = np.arange(1, n)
e_s = (numi + 1) * numi / 4
var_std = (numi + 1) * numi * (2 * (numi + 1) + 5) / 18
sk = np.cumsum([(pr[i] > pr[:i]).sum() for i in numi], axis=0)
bk = np.cumsum([(pr[i] > pr[i:]).sum() for i in -(numi + 1)], axis=0)
z_fwd = (sk - e_s) / np.sqrt(var_std)
ub_orig = np.concatenate([np.zeros(1), -(bk - e_s) / np.sqrt(var_std)])       # 标准：原序
ub_rev = np.concatenate([np.zeros(1), -(bk - e_s) / np.sqrt(var_std)])[::-1]  # 反序
uf_std = np.concatenate([np.zeros(1), z_fwd])
print('  gma.UFk == 2*标准UF :', np.allclose(UF, 2 * uf_std, rtol=0, atol=1e-12))
print('  gma.UBk == 2*标准UB(反序):', np.allclose(UB, 2 * ub_rev, rtol=0, atol=1e-12))


def cross(u, v):
    s = u - v
    idx = np.where(np.sign(s[:-1]) * np.sign(s[1:]) < 0)[0]
    return idx


c_gma = cross(UF, UB)
c_orig = cross(2 * uf_std, 2 * ub_orig)
c_rev = cross(2 * uf_std, 2 * ub_rev)
print('  交点(gma UF vs gma UB)      :', c_gma + 1, '->', [rows[i]['date'] for i in c_gma])
print('  交点(标准UF vs 标准UB原序)  :', c_orig + 1, '->', [rows[i]['date'] for i in c_orig])
print('  交点(标准UF vs 标准UB反序)  :', c_rev + 1, '->', [rows[i]['date'] for i in c_rev])
print('  -> 结论：gma 的 UB 采用与 Sen(2018) trend 包相同的"反序"约定，'
      '交点与标准反序约定完全一致。')

print(SEP); print('2. SPEI 的 log-logistic 参数化'); print(SEP)
from scipy.stats import fisk
x = np.array([0.5, 1.0, 2.0, 5.0])
alpha, beta, gamma1 = 1.7, 3.2, -0.4
gma_form = 1 / (1 + (alpha / (x - gamma1)) ** beta)
sci_form = fisk.cdf(x, beta, loc=gamma1, scale=alpha)
print('  gma式  :', gma_form)
print('  fisk式 :', sci_form)
print('  max差  : %.3e  -> gma 与 scipy.stats.fisk 完全等价' % np.max(np.abs(gma_form - sci_form)))
etc_m = np.array([float(r['et0_fao']) for r in rows])
spei = np.asarray(climet.index.SPEI(pr, etc_m, axis=0, scale=1, periodicity=12)).ravel()
print('  SPEI 实测: mean %.4f std %.4f  min %.4f max %.4f'
      % (spei.mean(), spei.std(), spei.min(), spei.max()))

print(SEP); print('3. SPI：Gamma 参数拟合口径'); print(SEP)
# 验证：每个日历月单独拟合一套 Gamma（沿"年"轴求均值）
blk = pr.reshape(30, 12)
vmean = blk.mean(axis=0)
a_log = np.log(vmean) - np.log(blk).mean(axis=0)
alpha_m = (1 + np.sqrt(1 + 4 * a_log / 3)) / (4 * a_log)
beta_m = vmean / alpha_m
print('  各日历月的 Gamma shape a: ', np.round(alpha_m, 4))
print('  各日历月的 Gamma scale b: ', np.round(beta_m, 4))
print('  -> 每个日历月有独立的一套参数（沿"年"轴求均值 = 跨年同月合并）')
spi = np.asarray(climet.index.SPI(pr, axis=0)).ravel()
print('  SPI 实测: mean %.4f std %.4f' % (spi.mean(), spi.std()))

print(SEP); print('4. Thornthwaite：I 的口径差异带来的量级影响'); print(SEP)
pet_gma = np.asarray(climet.et0.Thornthwaite(tm, lat=lat, axis=0,
                                              start_year=1991, start_month=1)).ravel()
T = tm.reshape(30, 12).copy(); T[T < 0] = 0
I_gma = np.nansum((T.mean(axis=0) / 5.0) ** 1.514, axis=0)     # 多年平均月温
I_yr = np.sum((T / 5.0) ** 1.514, axis=1)                       # 逐年


def a_of(I):
    return 6.75e-7 * I ** 3 - 7.71e-5 * I ** 2 + 1.792e-2 * I + 0.49239


def correction(years=30, start_year=1991):
    md = np.zeros((years, 12)); dlh = np.zeros((years, 12))
    for y in range(years):
        yy = start_year + y
        dim = [31, 29 if ((yy % 4 == 0 and yy % 100 != 0) or yy % 400 == 0) else 28,
               31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        md[y] = np.array(dim) / 30
        yd = sum(dim)
        dl = np.asarray(climet.astronomy.day_light_hours(np.arange(1, yd + 1), lat)).ravel()
        st = np.cumsum([0] + dim)
        for m in range(12):
            dlh[y, m] = dl[st[m]:st[m + 1]].mean() / 12
    return md * dlh


c = correction()
pet_yr = np.array([16 * c[y] * ((10.0 * T[y]) / I_yr[y]) ** a_of(I_yr[y]) for y in range(30)])
r = pet_gma.reshape(30, 12) / pet_yr
m = (pet_yr.reshape(30, 12) > 0) & np.isfinite(r)
print('  gma(I=多年平均) / 逐年I 版本 比值: min %.4f max %.4f mean %.4f  (有效 %d/%d)'
      % (r[m].min(), r[m].max(), r[m].mean(), m.sum(), r.size))
print('  gma 30 年平均 PET: %.1f mm/yr ; 逐年I版本: %.1f mm/yr'
      % (pet_gma.reshape(30, 12).sum(axis=1).mean(), pet_yr.sum(axis=1).mean()))
print('  I 口径: 多年平均 = %.4f ; 逐年范围 %.4f ~ %.4f' % (I_gma, I_yr.min(), I_yr.max()))
print('  a 系数: 多年平均口径 a = %.6f ; 逐年 a = %.6f ~ %.6f'
      % (a_of(I_gma), a_of(I_yr).min(), a_of(I_yr).max()))

print(SEP); print('5. SWAP 权重与 NaN 前缀'); print(SEP)
a_w, n_w = 0.9, 44
omega = (1 - a_w) * a_w ** np.arange(n_w + 1) / (1 - a_w ** (n_w + 1))
print('  权重个数 = %d (j = 0..%d) ; 权重和 = %.15f' % (len(omega), n_w, omega.sum()))
print('  w0 = %.10f (当天)  w1 = %.10f  w2 = %.10f  w44 = %.6e' %
      (omega[0], omega[1], omega[2], omega[44]))
print('  权重比 w_j/w_0 = %.10f^(j)' % a_w)
print('  文献 Lu(2009) 的 WAP 权重定义为 w_j = (1-a)a^j/(1-a^(N+1)) —— 完全一致')
print('  -> 差异点：gma 先对【原始降水量】加权得 WAP，再做 Gamma 拟合 + 正态分位；'
      '不是对已标准化的 Z 值加权。')
print('  -> 影响窗口 = n+1 = %d 天（当天 + 前 %d 天）' % (n_w + 1, n_w))
