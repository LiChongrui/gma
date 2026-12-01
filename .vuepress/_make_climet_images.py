# -*- coding: utf-8 -*-
"""climet 文档配图：全部由真实 ERA5 数据与 gma 实测输出绘制。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import csv
import math
import datetime
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

IMGDIR = r'D:\github\gma\.vuepress\public\img\climet'
os.makedirs(IMGDIR, exist_ok=True)

LAT, ELE = 43.8256, 836.0
MON = r'D:\github\gma\.vuepress\public\data\monthly_ERA5_1991-2020.csv'
DAY = r'D:\github\gma\.vuepress\public\data\daily_ERA5_1991-2020.csv'

plt.rcParams.update({
    'font.size': 9, 'axes.grid': True, 'grid.alpha': 0.3, 'grid.linestyle': ':',
    'axes.spines.top': False, 'axes.spines.right': False, 'figure.dpi': 130,
    'legend.frameon': False, 'axes.titlesize': 10, 'savefig.bbox': 'tight',
})

with open(MON, newline='', encoding='utf-8') as f:
    mrows = list(csv.DictReader(f))
mdates = [r['date'] for r in mrows]
mpre = np.array([float(r['pr']) for r in mrows])
met0 = np.array([float(r['et0_fao']) for r in mrows])
mtem = np.array([float(r['tmean']) for r in mrows])

with open(DAY, newline='', encoding='utf-8') as f:
    drows = list(csv.DictReader(f))
ddates = np.array([r['date'] for r in drows])
dtmax = np.array([float(r['tmax']) for r in drows])
dtmin = np.array([float(r['tmin']) for r in drows])
dprs = np.array([float(r['pres']) for r in drows])
dwin = np.array([float(r['wind']) for r in drows])
drhu = np.array([float(r['rh']) for r in drows])
dssh = np.array([float(r['ssh']) for r in drows])
dpr = np.array([float(r['pr']) for r in drows])
det0 = np.array([float(r['et0_fao']) for r in drows])
doy = np.array([datetime.date(int(d[:4]), int(d[5:7]), int(d[8:10])).timetuple().tm_yday
                for d in ddates])


def save(fig, name):
    path = os.path.join(IMGDIR, name)
    fig.savefig(path)
    plt.close(fig)
    print('saved', name, os.path.getsize(path) // 1024, 'KB')


# ---------------------------------------------------------------- astronomy
days = np.arange(1, 366)
delta = np.asarray(climet.astronomy.declination(days)).ravel()
dr_gma = np.asarray(climet.astronomy.earth_sun_relative_distance(days)).ravel()
dr_fao = 1 + 0.033 * np.cos(2 * np.pi * days / 365)
ws = np.asarray(climet.astronomy.time_angle(days, LAT)).ravel()
nlight = np.asarray(climet.astronomy.day_light_hours(days, LAT)).ravel()
ra = np.asarray(climet.astronomy.solar_radiation_flux_oa(days, LAT)).ravel()

fig, axs = plt.subplots(2, 3, figsize=(12, 6.4))
ax = axs[0, 0]
ax.plot(days, delta, color='#2f6fb0')
ax.set_title('Solar declination  $\\delta$ (rad)')
ax.set_xlabel('Day of year')
ax = axs[0, 1]
ax.plot(days, dr_gma, color='#c0504d', label='gma 3.0.4.1')
ax.plot(days, dr_fao, color='#2f6fb0', ls='--', label='FAO-56 Eq.23')
ax.set_title('Earth-Sun distance  $d_r$')
ax.set_xlabel('Day of year')
ax.legend(loc='center', fontsize=8)
ax = axs[0, 2]
ax.plot(days, ws, color='#2f6fb0')
ax.set_title('Sunset hour angle  $\\omega_s$ (rad)')
ax.set_xlabel('Day of year')
ax = axs[1, 0]
ax.plot(days, nlight, color='#2f6fb0')
ax.set_title('Daylight hours  $N$ (h)')
ax.set_xlabel('Day of year')
ax = axs[1, 1]
ax.plot(days, ra, color='#2f6fb0')
ax.set_title('Extraterrestrial radiation  $R_a$ (MJ m$^{-2}$ d$^{-1}$)')
ax.set_xlabel('Day of year')
ax = axs[1, 2]
ax.axis('off')
ax.text(0.04, 0.80, 'FAO-56 reference', fontsize=10, color='#222')
ax.text(0.04, 0.60,
        'Eq.23   d_r = 1 + 0.033 cos(2\u03c0J/365)\n'
        'Eq.24   \u03b4 = 0.409 sin(2\u03c0J/365 - 1.39)\n'
        'Eq.25   \u03c9_s = arccos(-tan\u03c6 tan\u03b4)\n'
        'Eq.34   N = 24 \u03c9_s / \u03c0\n'
        'Eq.21   R_a = (24\u00d760/\u03c0) G_sc d_r [\u03c9_s sin\u03c6 sin\u03b4\n'
        '                        + cos\u03c6 cos\u03b4 sin\u03c9_s]',
        transform=ax.transAxes, fontsize=8.5, color='#444', va='top', family='DejaVu Sans')
ax.text(0.04, 0.06, f'Latitude {LAT}\u00b0N   |   ERA5, 1991-2020',
        transform=ax.transAxes, fontsize=8.5, color='#666')
fig.suptitle('climet.astronomy — FAO-56 astronomical terms')
fig.tight_layout(rect=(0, 0, 1, 0.96))
save(fig, 'astronomy_annual.png')

# ---------------------------------------------------------------- Penman-Monteith
pm = np.asarray(climet.et0.PenmanMonteith(dprs, dwin, dtmax, dtmin, drhu, dssh,
                                           LAT, doy, ELE)).ravel()
fig, axs = plt.subplots(2, 1, figsize=(9.5, 6.2), sharex=False)
ax = axs[0]
m = (ddates >= '1995-06-01') & (ddates <= '1995-08-31')
ax.plot(np.arange(m.sum()), pm[m], color='#2f6fb0', lw=1.2, label='gma PenmanMonteith')
ax.plot(np.arange(m.sum()), det0[m], color='#c0504d', lw=1.0, ls='--',
        label='ERA5 official FAO-56 ET$_0$')
ax.set_title('Daily reference evapotranspiration, summer 1995 (Urumqi)')
ax.set_ylabel('ET$_0$ (mm d$^{-1}$)')
ax.legend(fontsize=8)
ax = axs[1]
doy_mean = np.zeros(365)
pm_mean = np.zeros(365)
for d in range(1, 366):
    sel = doy == d
    pm_mean[d - 1] = pm[sel].mean()
ax.plot(np.arange(1, 366), doy_mean, color='#2f6fb0', lw=1.4,
        label='gma PenmanMonteith (30-yr mean)')
ax.plot(np.arange(1, 366), pm_mean, color='#c0504d', lw=1.1, ls='--',
        label='ERA5 official ET$_0$ (30-yr mean)')
ax.set_xlabel('Day of year')
ax.set_ylabel('ET$_0$ (mm d$^{-1}$)')
ax.set_title('Climatological mean daily ET$_0$ (1991-2020)')
ax.legend(fontsize=8)
save(fig, 'et0_penmanmonteith.png')

# ---------------------------------------------------------------- Hargreaves
hg = np.asarray(climet.et0.Hargreaves(dtmax, dtmin, lat=LAT, axis=0,
                                      start_year=1991, start_day_of_year=1)).ravel()
fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
ax = axs[0]
m = (ddates >= '1995-06-01') & (ddates <= '1995-08-31')
ax.plot(np.arange(m.sum()), hg[m], color='#e08b1a', lw=1.2, label='gma Hargreaves')
ax.plot(np.arange(m.sum()), pm[m], color='#2f6fb0', lw=1.0, label='gma PenmanMonteith')
ax.plot(np.arange(m.sum()), det0[m], color='#c0504d', lw=1.0, ls='--',
        label='ERA5 official ET$_0$')
ax.set_title('Summer 1995 (Urumqi)')
ax.set_xlabel('Day')
ax.set_ylabel('ET$_0$ (mm d$^{-1}$)')
ax.legend(fontsize=8)
ax = axs[1]
hg_mean = np.zeros(365)
for d in range(1, 366):
    sel = doy == d
    hg_mean[d - 1] = hg[sel].mean()
ax.plot(np.arange(1, 366), hg_mean, color='#e08b1a', lw=1.4, label='gma Hargreaves')
ax.plot(np.arange(1, 366), pm_mean, color='#2f6fb0', lw=1.1, label='gma PenmanMonteith')
ax.plot(np.arange(1, 366), pm_mean, color='#c0504d', lw=1.0, ls='--',
        label='ERA5 official ET$_0$')
ax.set_xlabel('Day of year')
ax.set_ylabel('ET$_0$ (mm d$^{-1}$)')
ax.set_title('Climatological mean daily ET$_0$ (1991-2020)')
ax.legend(fontsize=8)
save(fig, 'et0_hargreaves.png')

# ---------------------------------------------------------------- Thornthwaite
pet = np.asarray(climet.et0.Thornthwaite(mtem, lat=LAT, axis=0,
                                          start_year=1991, start_month=1)).ravel()
pet_m = pet.reshape(30, 12).mean(axis=0)
et0_m = met0.reshape(30, 12).mean(axis=0)
fig, ax = plt.subplots(figsize=(8.2, 4.2))
x = np.arange(1, 13)
ax.bar(x - 0.19, et0_m, width=0.38, color='#c0504d', label='ERA5 FAO-56 ET$_0$')
ax.bar(x + 0.19, pet_m, width=0.38, color='#2f6fb0', label='gma Thornthwaite PET')
ax.set_xticks(x)
ax.set_xticklabels(['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                    'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
ax.set_ylabel('Monthly amount (mm)')
ax.set_title('Monthly potential evapotranspiration, 1991-2020 mean (Urumqi)')
ax.legend(fontsize=8)
save(fig, 'et0_thornthwaite.png')

# ---------------------------------------------------------------- SPI / SPEI
spi = np.asarray(climet.index.SPI(mpre, axis=0, scale=1, periodicity=12)).ravel()
spei = np.asarray(climet.index.SPEI(mpre, met0, axis=0, scale=1, periodicity=12)).ravel()
t = np.arange(len(spi))
fig, axs = plt.subplots(2, 1, figsize=(10, 6.4), sharex=True)
ax = axs[0]
ax.plot(t, spi, color='#2f6fb0', lw=0.8)
ax.axhline(-2, color='#c0504d', ls='--', lw=0.9)
ax.axhline(2, color='#2f6fb0', ls='--', lw=0.9)
ax.fill_between(t, -10, -2, color='#c0504d', alpha=0.08)
ax.set_ylabel('SPI')
ax.set_title('SPI, 1-month scale (1991-2020, Urumqi)')
ax = axs[1]
ax.plot(t, spei, color='#e08b1a', lw=0.8)
ax.axhline(-2, color='#c0504d', ls='--', lw=0.9)
ax.fill_between(t, -10, -2, color='#c0504d', alpha=0.08)
ax.set_ylabel('SPEI')
ax.set_xlabel('Months since 1991-01')
ax.set_title('SPEI, 1-month scale (1991-2020, Urumqi)')
fig.tight_layout()
save(fig, 'index_spi_spei.png')

# ---------------------------------------------------------------- SWAP
swap = np.asarray(climet.index.SWAP(dpr, axis=0)).ravel()
fig, ax = plt.subplots(figsize=(10, 4.4))
ax.plot(np.arange(len(swap)), swap, color='#2f6fb0', lw=0.7)
ax.axhline(0, color='0.4', lw=0.8)
ax.set_xlabel('Days since 1991-01-01')
ax.set_ylabel('SWAP')
ax.set_title('SWAP — standardized weighted anomaly of precipitation (1991-2020, Urumqi)')
save(fig, 'index_swap.png')

# ---------------------------------------------------------------- CWDI
cwdi = np.asarray(climet.index.CWDI(dpr, det0, axis=0)).ravel()
fig, ax = plt.subplots(figsize=(10, 4.4))
ax.plot(np.arange(len(cwdi)), cwdi, color='#e08b1a', lw=0.7)
ax.set_xlabel('Days since 1991-01-01')
ax.set_ylabel('CWDI')
ax.set_title('CWDI — crop water deficit index (1991-2020, Urumqi)')
save(fig, 'index_cwdi.png')

# ---------------------------------------------------------------- Mann-Kendall
mk = climet.diagnosis.MannKendall(mpre, axis=0)
uf = np.asarray(mk.UFk).ravel()
ub = np.asarray(mk.UBk).ravel()
fig, ax = plt.subplots(figsize=(9.5, 4.4))
ax.plot(t, uf, color='#2f6fb0', lw=1.1, label='UF$_k$')
ax.plot(t, ub, color='#c0504d', lw=1.1, label='UB$_k$')
ax.axhline(0, color='0.4', lw=0.8)
ax.set_xlabel('Months since 1991-01')
ax.set_ylabel('Standardized statistic')
ax.set_title('Mann-Kendall test on monthly precipitation (1991-2020, Urumqi)')
ax.legend(fontsize=8)
save(fig, 'diagnosis_mk.png')

# ---------------------------------------------------------------- change points
res_p = climet.diagnosis.Pettitt(mpre, axis=0)
res_b = climet.diagnosis.Buishand(mpre, axis=0, method='Q')
res_s = climet.diagnosis.SNHT(mpre, axis=0)
labels = ['Pettitt', "Buishand 'Q'", 'SNHT']
locs = [res_p.loc, res_b.loc, res_s.loc]
fig, ax = plt.subplots(figsize=(7.4, 3.4))
ax.barh(labels, locs, color=['#2f6fb0', '#e08b1a', '#7a9e3f'])
for i, v in enumerate(locs):
    ax.text(v + 3, i, mdates[v - 1], va='center', fontsize=9)
ax.set_xlabel('Change-point index (month)')
ax.set_title('Detected change points in monthly precipitation')
ax.set_xlim(0, max(locs) * 1.35)
save(fig, 'diagnosis_changepoint.png')

print('all images done')
