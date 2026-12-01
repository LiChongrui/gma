# -*- coding: utf-8 -*-
"""第十二阶段：以源码为准，逐位复刻 gma 3.0.4.1 的全部 climet 公式，
并与已安装二进制 (pyd) 输出比对；同时与 FAO-56 / 各家文献公式比对。

源码位置: D:\\github\\gma-code\\gma 3.0.x\\gma\\_algos\\climet\\{et0,cmana,clindex,meindex}.py
"""
import sys, os, csv, math
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
from scipy import stats as sps

SEP = '=' * 78
DATA = r'D:\github\gma\.vuepress\public\data'
rows = list(csv.DictReader(open(os.path.join(DATA, 'monthly_ERA5_1991-2020.csv'),
                                newline='', encoding='utf-8')))
drows = list(csv.DictReader(open(os.path.join(DATA, 'daily_ERA5_1991-2020.csv'),
                                  newline='', encoding='utf-8')))
pr_m = np.array([float(r['pr']) for r in rows])
tm_m = np.array([float(r['tmean']) for r in rows])
pr_d = np.array([float(r['pr']) for r in drows])
tmax_d = np.array([float(r['tmax']) for r in drows])
tmin_d = np.array([float(r['tmin']) for r in drows])
lat = 43.8256

RESULTS = []


def report(name, gma_v, src_v, note=''):
    g = np.asarray(gma_v, dtype=float).ravel()
    s = np.asarray(src_v, dtype=float).ravel()
    fin = np.isfinite(g) & np.isfinite(s)
    if fin.sum() == 0:
        d = float('nan')
    else:
        d = float(np.max(np.abs(g[fin] - s[fin])))
    nan_match = int(np.isnan(g).sum() == np.isnan(s).sum())
    RESULTS.append((name, d, nan_match, note))
    print('  %-26s max|gma-src| = %.3e   NaN数一致=%d  %s' % (name, d, nan_match, note))


def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)


# =====================================================================
print(SEP); print('A. astronomy —— 源码复刻 vs 二进制 vs FAO-56'); print(SEP)

days = np.arange(1, 367)
dec_src = 0.409 * np.sin(2 * np.pi * days / 365 - 1.39)
report('declination', climet.astronomy.declination(days), dec_src,
       'FAO-56 Eq.24')

dr_fao = 1 + 0.033 * np.cos(2 * np.pi * days / 365)
report('earth_sun_rel_dist', climet.astronomy.earth_sun_relative_distance(days),
       dr_fao ** -1, 'FAO-56 Eq.23 取倒数')
print('     -> 与 FAO dr 的关系: gma = 1/dr_fao, max|gma*dr-1| = %.3e'
      % np.max(np.abs(climet.astronomy.earth_sun_relative_distance(days) * dr_fao - 1)))

latv = np.array([-60., -30., 0., 23.5, 43.8256, 60.])
ws_src = np.arccos(-np.tan(np.deg2rad(latv))[None, :]
                   * np.tan(dec_src[:, None]))
report('time_angle', climet.astronomy.time_angle(days, latv), ws_src,
       'FAO-56 Eq.25')

ra_src = (24 * 60 / np.pi * 0.082 * dr_fao[:, None]
          * (ws_src * np.sin(np.deg2rad(latv))[None, :] * np.sin(dec_src[:, None])
             + np.cos(np.deg2rad(latv))[None, :] * np.cos(dec_src[:, None]) * np.sin(ws_src)))
report('solar_radiation_flux_oa', climet.astronomy.solar_radiation_flux_oa(days, latv),
       ra_src, 'FAO-56 Eq.21 (内部用正确dr)')

nd_src = 24 * ws_src / np.pi
report('day_light_hours', climet.astronomy.day_light_hours(days, latv), nd_src,
       'FAO-56 Eq.25 N=24w/pi')

# =====================================================================
print(SEP); print('B. et0 —— 源码复刻 vs 二进制'); print(SEP)

# ---- PenmanMonteith ----
n = len(drows)
prs = np.full(n, 950.0)
win = np.full(n, 2.0)
rhu = np.full(n, 60.0)
ssh = np.full(n, 6.0)
ele = np.full(n, 500.0)
doy_d = np.array([int(r['date'][8:10]) for r in drows])
# 真日序（day of year）
_doy_d = []
for r in drows:
    y = int(r['date'][:4]); m = int(r['date'][5:7]); d = int(r['date'][8:10])
    _doy_d.append((np.datetime64(f'{y}-{m:02d}-{d:02d}') - np.datetime64(f'{y}-01-01')).astype(int) + 1)
doy_d = np.array(_doy_d)

dec_p = 0.409 * np.sin(2 * np.pi * doy_d / 365 - 1.39)
dr_p = 1 + 0.033 * np.cos(2 * np.pi * doy_d / 365)
rad = np.deg2rad(lat)
ws_p = np.arccos(-np.tan(rad) * np.tan(dec_p))
ra_p = 24 * 60 / np.pi * 0.082 * dr_p * (ws_p * np.sin(rad) * np.sin(dec_p)
                                         + np.cos(rad) * np.cos(dec_p) * np.sin(ws_p))
nd_p = 24 * ws_p / np.pi
e0_tmax = 0.6108 * np.exp(17.27 * tmax_d / (tmax_d + 237.3))
e0_tmin = 0.6108 * np.exp(17.27 * tmin_d / (tmin_d + 237.3))
es = 0.5 * (e0_tmax + e0_tmin)
u = 4.87 * win / np.log(67.8 * 10 - 5.42)
ea = rhu / 100 * es
rso = (0.75 + 2 * ele / 100000) * ra_p
rs = (0.25 + 0.5 * ssh / nd_p) * ra_p
rn = ((1 - 0.23) * rs
      - (4.903 / 1e9) * 0.5 * ((tmax_d + 273.15) ** 4 + (tmin_d + 273.15) ** 4)
      * (0.34 - 0.14 * ea ** 0.5) * (1.35 * rs / rso - 0.35))
rc = 0.00163 * prs * 0.1 / 2.45
t_mean = (tmax_d + tmin_d) * 0.5
dt = 4098 * 0.6108 * np.exp(17.27 * t_mean / (t_mean + 237.3)) / (t_mean + 237.3) ** 2
pm_src = (rc * 900 * u * (es - ea) / (t_mean + 273.15) / (dt + rc * (1 + 0.34 * u))
          + 0.408 * dt * rn / (dt + rc * (1 + 0.34 * u)))
report('PenmanMonteith',
       climet.et0.PenmanMonteith(prs, win, tmax_d, tmin_d, rhu, ssh, lat, doy_d, ele),
       pm_src, 'FAO-56 Eq.6')
# FAO-56 原文用 273.16
rn316 = ((1 - 0.23) * rs
         - (4.903 / 1e9) * 0.5 * ((tmax_d + 273.16) ** 4 + (tmin_d + 273.16) ** 4)
         * (0.34 - 0.14 * ea ** 0.5) * (1.35 * rs / rso - 0.35))
pm316 = (rc * 900 * u * (es - ea) / (t_mean + 273.16) / (dt + rc * (1 + 0.34 * u))
         + 0.408 * dt * rn316 / (dt + rc * (1 + 0.34 * u)))
g_pm = np.asarray(climet.et0.PenmanMonteith(prs, win, tmax_d, tmin_d, rhu, ssh, lat, doy_d, ele))
print('     -> 与 FAO-56(273.16) 的相对差: max = %.3e' % np.max(np.abs(g_pm - pm316) / np.abs(pm316)))

# ---- Hargreaves ----
# 源码用 pd.date_range(start_day, periods=n).dayofyear → 连续日期的真实日序（含闰年循环）
import pandas as pd
doys_h = pd.date_range(pd.to_datetime('19911', format='%Y%j'),
                       periods=len(drows)).dayofyear.values
dec_h = 0.409 * np.sin(2 * np.pi * doys_h / 365 - 1.39)
dr_h = 1 + 0.033 * np.cos(2 * np.pi * doys_h / 365)
rad_h = np.deg2rad(lat)
ws_h = np.arccos(-np.tan(rad_h) * np.tan(dec_h))
ra_h = 24 * 60 / np.pi * 0.082 * dr_h * (ws_h * np.sin(rad_h) * np.sin(dec_h)
                                        + np.cos(rad_h) * np.cos(dec_h) * np.sin(ws_h))
t_mean_h = (tmax_d + tmin_d) * 0.5
ha_src = 0.0023 * (t_mean_h + 17.8) * (tmax_d - tmin_d) ** 0.5 * 0.408 * ra_h
report('Hargreaves', climet.et0.Hargreaves(tmax_d, tmin_d, lat=lat,
                                           start_year=1991, start_day_of_year=1),
       ha_src, '0.0023*0.408*dT^0.5')
ha_fao56 = 0.0023 * (t_mean_h + 17.8) * (tmax_d - tmin_d) ** 0.408 * ra_h
g_ha = np.asarray(climet.et0.Hargreaves(tmax_d, tmin_d, lat=lat,
                                         start_year=1991, start_day_of_year=1))
ratio = g_ha / ha_fao56
ok = np.isfinite(ratio)
print('     -> gma/FAO-56(Eq.52) 逐日比值: min %.6f max %.6f (有效 %d/%d)'
      % (ratio[ok].min(), ratio[ok].max(), ok.sum(), len(ratio)))
norm = ratio[ok] / (tmax_d[ok] - tmin_d[ok]) ** 0.092
print('     -> 比值/(dT^0.092) 恒为: %.8f  (相对极差 %.3e)'
      % (norm.mean(), np.ptp(norm) / abs(norm.mean())))

# ---- Thornthwaite ----
def tw_source(tem, lat_, start_year=1991, start_month=1):
    """复刻 ETThornthwaite"""
    years = 30
    T = tm_m.reshape(years, 12).copy()
    T[T < 0] = 0.0
    # _correct_ : md = 月日数/30 ; dlh = 月内昼长均值/12
    md = np.zeros((years, 12))
    dlh = np.zeros((years, 12))
    for y in range(years):
        yy = start_year + y
        days_in = [31, 29 if is_leap(yy) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        md[y] = np.array(days_in) / 30
        year_days = sum(days_in)
        dl_year = np.asarray(
            climet.astronomy.day_light_hours(np.arange(1, year_days + 1), lat_)).ravel()
        st = np.cumsum([0] + days_in)
        for m in range(12):
            dlh[y, m] = dl_year[st[m]:st[m + 1]].mean() / 12
    c = md * dlh
    mean_tht = np.nanmean(T, axis=0)                 # (12,) 多年平均月温
    I = np.nansum((mean_tht / 5.0) ** 1.514, axis=0)  # 标量
    a = 6.75e-7 * I ** 3 - 7.71e-5 * I ** 2 + 1.792e-2 * I + 0.49239
    return 16 * c * ((10.0 * T / I) ** a), I


tw_src, I = tw_source(tm_m, lat)
report('Thornthwaite', climet.et0.Thornthwaite(tm_m, lat=lat, axis=0,
                                                start_year=1991, start_month=1),
       tw_src, '1957版a + 多年平均I')
# 逐年 I 版本（对照，检验"多年平均I"这一差异点）
T2 = tm_m.reshape(30, 12).copy(); T2[T2 < 0] = 0
I_yr = np.sum((T2 / 5.0) ** 1.514, axis=1)
a_yr = 6.75e-7 * I_yr ** 3 - 7.71e-5 * I_yr ** 2 + 1.792e-2 * I_yr + 0.49239
print('     -> 源码热指数 I(多年平均) = %.10f ; 若逐年则 I 逐年 %.4f~%.4f'
      % (I, I_yr.min(), I_yr.max()))

# =====================================================================
print(SEP); print('C. diagnosis —— 源码复刻 vs 二进制'); print(SEP)

# ---- MannKendall ----
def mk_source(data):
    data = np.asarray(data, float)
    n = len(data)
    numi = np.arange(1, n)
    e = (numi + 1) * numi / 4
    var = (numi + 1) * numi * (2 * (numi + 1) + 5) / 72
    full = np.zeros((1,))
    sk = np.cumsum([(data[i] > data[:i]).sum() for i in numi], axis=0)
    ufk = np.concatenate([full, (sk - e) / np.sqrt(var)])
    bk = np.cumsum([(data[i] > data[i:]).sum() for i in -(numi + 1)], axis=0)
    ubk = np.concatenate([full, -(bk - e) / np.sqrt(var)])[::-1]
    return ufk, ubk


uf, ub = mk_source(pr_m)
gmk = climet.diagnosis.MannKendall(pr_m, axis=0)
report('MannKendall.UFk', gmk.UFk, uf)
report('MannKendall.UBk', gmk.UBk, ub)
# 与标准 MK 比较（Var 用 /18，UB 不反序）
n = len(pr_m)
numi = np.arange(1, n)
e_s = (numi + 1) * numi / 4
var_std = (numi + 1) * numi * (2 * (numi + 1) + 5) / 18
sk_s = np.cumsum([(pr_m[i] > pr_m[:i]).sum() for i in numi], axis=0)
z_std = (sk_s - e_s) / np.sqrt(var_std)
print('     -> 与标准MK的Z值之比 gma/Zstd: min %.10f max %.10f (恒=2 则仅方差分母不同)'
      % ((np.asarray(gmk.UFk)[1:] / z_std).min(), (np.asarray(gmk.UFk)[1:] / z_std).max()))
bk_s = np.cumsum([(pr_m[i] > pr_m[i:]).sum() for i in -(numi + 1)], axis=0)
ub_std_rev = np.concatenate([np.zeros(1), -(bk_s - e_s) / np.sqrt(var_std)])[::-1]
ub_std = np.concatenate([np.zeros(1), -(bk_s - e_s) / np.sqrt(var_std)])
print('     -> gma.UBk vs 2*标准UB(反序): max差 = %.3e   [恒等则 UB 曲线时间反序+方差同因子]'
      % np.max(np.abs(np.asarray(gmk.UBk) - 2 * ub_std_rev)))
print('     -> gma.UBk vs 2*标准UB(原序): max差 = %.3e'
      % np.max(np.abs(np.asarray(gmk.UBk) - 2 * ub_std)))
print('     -> gma.UBk[0]=%.6f  gma.UBk[-1]=%.6f ; gma.UFk[0]=%.6f gma.UFk[-1]=%.6f'
      % (gmk.UBk[0], gmk.UBk[-1], gmk.UFk[0], gmk.UFk[-1]))

# ---- Pettitt ----
def pettitt_source(data):
    rd = sps.rankdata(data)
    n = len(data)
    s = np.cumsum(rd)[:-1]
    numi = np.arange(1, n)
    u0 = np.abs(2 * s - numi * (n + 1))
    umax = u0.max()
    loc = u0.argmax() + 1
    p = np.clip(2 * np.exp(-6 * umax ** 2 / (n ** 3 + n ** 2)), 0, 1)
    return umax, loc, p


umax, loc, p = pettitt_source(pr_m)
gp = climet.diagnosis.Pettitt(pr_m, axis=0)
report('Pettitt.u_max', gp.u_max, umax)
report('Pettitt.loc', gp.loc, loc)
report('Pettitt.p', gp.p, p)
print('     -> p 值: gma %.10f ; WMO-1015近似式 %.10f ; 仅n^3式 %.10f'
      % (gp.p, 2 * np.exp(-6 * umax ** 2 / (n ** 3 + n ** 2)), 2 * np.exp(-6 * umax ** 2 / n ** 3)))

# ---- Buishand ----
def buishand_source(data, method='Q'):
    x = np.asarray(data, float)
    n = len(x)
    mean = x.mean()
    numi = np.arange(1, n + 1)
    s = np.cumsum(x) - numi * mean
    s_std = s / x.std()          # ddof=0 总体标准差
    if method == 'Q':
        return np.abs(s_std).max() / np.sqrt(n), np.abs(s_std).argmax() + 1
    if method == 'Range':
        return np.ptp(s_std) / np.sqrt(n), np.abs(s).argmax() + 1
    if method == 'LL Ration':
        v0 = s_std[:-1] / (numi[:-1] * (n - numi[:-1])) ** 0.5
        return np.abs(v0).max(), np.abs(s).argmax() + 1
    if method == 'U':
        return (s_std[:n - 1] ** 2).sum() / (n * (n + 1)), np.abs(s).argmax() + 1


FIELD = {'Q': 'Q', 'Range': 'R', 'LL Ration': 'R', 'U': 'U'}
for m in ['Q', 'Range', 'LL Ration', 'U']:
    g = climet.diagnosis.Buishand(pr_m, axis=0, method=m)
    sv, sl = buishand_source(pr_m, m)
    report('Buishand.%s' % m, getattr(g, FIELD[m]), sv)
    report('Buishand.%s.loc' % m, g.loc, sl)

# ---- SNHT ----
def snht_source(data):
    x = np.asarray(data, float)
    n = len(x)
    s = np.cumsum(x)[:-1]
    rs = x[::-1].cumsum(axis=0)[:-1]
    numi = np.arange(1, n)
    numir = np.cumsum(np.ones(n - 1))[::-1]
    mean = x.mean()
    vstd = x.std(ddof=1)
    z1 = (s - numi * mean) / vstd / numi
    z2 = (rs[::-1] - numir * mean) / vstd / (n - numi)
    t = numi * z1 ** 2 + (n - numi) * z2 ** 2
    return t.max(), t.argmax() + 1


tmax_v, tloc = snht_source(pr_m)
g_sn = climet.diagnosis.SNHT(pr_m, axis=0)
report('SNHT.MAXT', g_sn.MAXT, tmax_v)
report('SNHT.loc', g_sn.loc, tloc)

# =====================================================================
print(SEP); print('D. index —— 源码复刻 vs 二进制'); print(SEP)


def reshape_extend(data, periodicity):
    b = len(data) % periodicity
    add = 0 if b == 0 else periodicity - b
    d = np.pad(data, (0, add), mode='constant', constant_values=np.nan)
    return d.reshape((len(data) + add) // periodicity, periodicity, 1), add


def gamma_prob(block):
    """复刻 Probabilities.gamma (MLE)"""
    zeros = (block == 0).sum(axis=0, keepdims=True)
    pro0 = zeros / block.shape[0]
    b = block.copy()
    b[b == 0] = np.nan
    vmean = np.nanmean(b, axis=0, keepdims=True)
    log_vmean = np.log(vmean)
    vlogs = np.log(b)
    vmean_logs = np.nanmean(vlogs, axis=0, keepdims=True)
    a = log_vmean - vmean_logs
    alpha = (1 + np.sqrt(1 + 4 * a / 3)) / (4 * a)
    beta = vmean / alpha
    gp = sps.gamma.cdf(b, a=alpha, scale=beta, loc=0)
    return pro0 + (1 - pro0) * gp


def auto_fit_gamma(data, periodicity):
    blk, add = reshape_extend(data, periodicity)
    prob = gamma_prob(blk)
    res = sps.norm.ppf(prob)
    res = res.reshape(-1)
    return res[:len(res) - add] if add else res


# ---- PAP ----
def pap_source(pre, periodicity=12):
    blk, add = reshape_extend(np.asarray(pre, float), periodicity)
    vmean = np.nanmean(blk, axis=0, keepdims=True)
    ins = (blk - vmean) / vmean
    r = ins.reshape(-1)
    return r[:len(r) - add] if add else r


report('PAP', climet.index.PAP(pr_m, axis=0), pap_source(pr_m))

# ---- PCI ----
def pci_source(pre, periodicity=12):
    blk, add = reshape_extend(np.asarray(pre, float), periodicity)
    sq_sum = np.sum(blk ** 2, axis=1, keepdims=True)
    sum_sq = np.sum(blk, axis=1, keepdims=True) ** 2
    ins = sq_sum / sum_sq
    r = ins.reshape(-1)
    return r[:len(r) - add] if add else r


report('PCI', climet.index.PCI(pr_m, axis=0), pci_source(pr_m))

# ---- RMI ----
et0_m = np.asarray(climet.et0.Thornthwaite(tm_m, lat=lat, axis=0,
                                             start_year=1991, start_month=1)).ravel()
report('RMI', climet.index.RMI(pr_m, et0_m, axis=0), (pr_m - et0_m) / et0_m)

# ---- CWDI ----
def cwdi_source(pre, etc, weights=[0.1, 0.15, 0.2, 0.25, 0.3], dur=10):
    pre = np.asarray(pre, float).ravel()
    etc = np.asarray(etc, float).ravel()
    N = len(pre)
    x_len = len(weights) * dur
    res = np.full(N, np.nan)
    for i in range(x_len):
        d_num = (N - i) % x_len
        d_end = N - d_num
        cp, ce = pre[i:d_end], etc[i:d_end]
        ns = (cp.shape[0] // dur, dur)
        cp = cp.reshape(ns).sum(axis=1)
        ce = ce.reshape(ns).sum(axis=1)
        ic = (1 - cp / ce) * 100
        ic[ic < 0] = 0
        ic = ic.reshape(ic.shape[0] // len(weights), len(weights))
        res[(i + x_len - 1)::x_len] = (ic * np.array(weights)[None, :]).sum(axis=1)
    return res


# 用真实日尺度 PET：按月 Thornthwaite 值摊到该月每一天
et0_m_2d = et0_m.reshape(30, 12)
pet_d = np.concatenate([np.repeat(et0_m_2d[y], [31, 29 if is_leap(1991 + y) else 28, 31, 30,
                                                 31, 30, 31, 31, 30, 31, 30, 31])
                         for y in range(30)])
pet_d = pet_d[:len(pr_d)]
report('CWDI', climet.index.CWDI(pr_d, pet_d, axis=0), cwdi_source(pr_d, pet_d))
g_cw = np.asarray(climet.index.CWDI(pr_d, pet_d, axis=0))
print('     -> 数据 NaN: pr_d=%d et0_m=%d pet_d=%d'
      % (np.isnan(pr_d).sum(), np.isnan(et0_m).sum(), np.isnan(pet_d).sum()))
print('     -> CWDI NaN 前缀长度 = %d (源码: x_len-1 = %d)'
      % (np.isnan(g_cw).sum(), 5 * 10 - 1))
nanidx = np.where(np.isnan(g_cw))[0]
print('     -> CWDI NaN 下标: 首=%s 末=%s  连续? %s'
      % (nanidx[:5], nanidx[-5:], '前49连续' if len(nanidx) and nanidx[0] == 0 and nanidx[48] == 48 else '否'))
# NaN 成因：窗口内 降水和=0 且 需水量=0 -> 0/0
m10 = len(pr_d) // 10 * 10
w10 = pet_d[:m10].reshape(-1, 10).sum(axis=1)
p10 = pr_d[:m10].reshape(-1, 10).sum(axis=1)
zero_both = int(((w10 == 0) & (p10 == 0)).sum())
print('     -> 10日窗口中 降水和=0 且 需水量=0 的个数 = %d (0/0 -> NaN)' % zero_both)
print('     -> 需水量窗口和=0 的个数 = %d ; 降水窗口和=0 的个数 = %d'
      % (int((w10 == 0).sum()), int((p10 == 0).sum())))
print('     -> 排除前49个后仍 NaN 的个数 = %d'
      % int(np.isnan(g_cw[49:]).sum()))

# ---- SPI ----
report('SPI', climet.index.SPI(pr_m, axis=0), auto_fit_gamma(pr_m, 12))

# ---- SWAP ----
a_w, n_w = 0.9, 44
omega = (1 - a_w) * a_w ** np.arange(n_w + 1) / (1 - a_w ** (n_w + 1))
print('     omega: 长度 %d, 和 = %.15f, w0 = %.10f, w44 = %.3e'
      % (len(omega), omega.sum(), omega[0], omega[-1]))
wap = np.convolve(pr_d, omega, mode='valid')
wap_full = np.concatenate([np.zeros(n_w), wap])
swap_src = auto_fit_gamma(wap_full, 365)
report('SWAP', climet.index.SWAP(pr_d, axis=0), swap_src)
g_swap = np.asarray(climet.index.SWAP(pr_d, axis=0))
print('     -> NaN 前缀长度 = %d (源码: 卷积补零 %d 个 -> gamma 拟合时 0 置 NaN)'
      % (np.isnan(g_swap).sum(), n_w))

print(SEP); print('汇总：源码复刻 vs 二进制'); print(SEP)
bad = [r for r in RESULTS if not (r[1] == 0.0 and r[2] == 1)]
for name, d, nm, note in RESULTS:
    flag = 'OK ' if (d == 0.0 and nm == 1) else '!! '
    print('%s%-26s d=%.3e  NaN一致=%d  %s' % (flag, name, d, nm, note))
print()
print('不一致项数量: %d / %d' % (len(bad), len(RESULTS)))
