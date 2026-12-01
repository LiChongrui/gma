# -*- coding: utf-8 -*-
"""climet 文档配图（补充）：PAP / PCI / RMI —— 真实 ERA5 数据 + gma 实测输出。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import csv
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

IMGDIR = r'D:\github\gma\.vuepress\public\img\climet'
os.makedirs(IMGDIR, exist_ok=True)
MON = r'D:\github\gma\.vuepress\public\data\monthly_ERA5_1991-2020.csv'

plt.rcParams.update({
    'font.size': 9, 'axes.grid': True, 'grid.alpha': 0.3, 'grid.linestyle': ':',
    'axes.spines.top': False, 'axes.spines.right': False, 'figure.dpi': 130,
    'legend.frameon': False, 'axes.titlesize': 10, 'savefig.bbox': 'tight',
})

# 中文约定：偏多（增）用红，偏少（减）用绿
C_UP, C_DOWN = '#D0342C', '#2E8B57'

with open(MON, newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
dates = [r['date'] for r in rows]
pre = np.array([float(r['pr']) for r in rows])
et0 = np.array([float(r['et0_fao']) for r in rows])
years = np.array([int(d[:4]) for d in dates])
months = np.array([int(d[5:7]) for d in dates])


def save(fig, name):
    path = os.path.join(IMGDIR, name)
    fig.savefig(path)
    plt.close(fig)
    print('saved', name, os.path.getsize(path) // 1024, 'KB')


def xlabels_per_year():
    """360 个月 → 30 个年份刻度。"""
    return [i for i in range(len(dates)) if months[i] == 1]


# ---------------------------------------------------------------- PAP
pap = np.asarray(climet.index.PAP(pre, axis=0)).ravel()
fig, ax = plt.subplots(figsize=(9.2, 3.6))
x = np.arange(len(pap))
ax.bar(x, pap, width=1.0,
       color=[C_UP if v >= 0 else C_DOWN for v in pap], linewidth=0)
ax.axhline(0, color='#444444', lw=0.8)
# 各日历月的多年平均距平
for m in range(1, 13):
    sel = pap[months == m]
    ax.plot(x[months == m], np.full(sel.shape, sel.mean()),
            color='black', lw=1.4, marker='o', ms=2.5, zorder=5)
tk = [i for i in range(len(dates)) if months[i] == 1 and years[i] % 5 == 1]
ax.set_xticks(tk)
ax.set_xticklabels([str(years[i]) for i in tk], fontsize=8, rotation=0)
ax.set_xlim(0, len(pap))
ax.set_ylabel('PAP  (P - Pmean) / Pmean')
ax.set_title('PAP — precipitation anomaly vs. multi-year mean (1991-2020, Urumqi)\n'
             'red = above normal, green = below normal; black dots = calendar-month means')
ax.text(0.005, 0.97, 'min %.4f (%s)    max %.4f (%s)'
        % (pap.min(), dates[int(np.argmin(pap))],
           pap.max(), dates[int(np.argmax(pap))]),
        transform=ax.transAxes, va='top', fontsize=8, color='#333333')
save(fig, 'index_pap.png')

# ---------------------------------------------------------------- PCI
pci = np.asarray(climet.index.PCI(pre, axis=0)).ravel()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 3.4))

# 左：各月降水占全年的比例（30 年平均）
share = np.zeros(12)
for y in range(1991, 2021):
    sel = (years == y)
    tot = pre[sel].sum()
    for m in range(1, 13):
        share[m - 1] += pre[sel & (months == m)].sum() / tot
share /= 30.0
ax1.bar(np.arange(1, 13), share * 100, color='#3B6FB6', width=0.72)
ax1.set_xticks(np.arange(1, 13))
ax1.set_xticklabels(['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12'])
ax1.set_xlabel('Month')
ax1.set_ylabel('Share of annual precipitation (%)')
ax1.set_title('Monthly precipitation concentration (1991-2020 mean)')
ax1.text(0.02, 0.95, 'Jun-Aug total: %.1f%%' % (share[5:8].sum() * 100),
         transform=ax1.transAxes, va='top', fontsize=8, color='#333333')

# 右：逐年 PCI
ax2.plot(years[::12], pci[:len(years[::12])], color='#3B6FB6', lw=1.4, marker='o', ms=3)
ax2.axhline(pci.mean(), color='#C0392B', ls='--', lw=1.0,
            label='30-yr mean %.4f' % pci.mean())
ax2.set_xlabel('Year')
ax2.set_ylabel('PCI')
ax2.set_title('Annual Precipitation Concentration Index')
ax2.set_ylim(0, max(pci) * 1.35)
ax2.legend(loc='upper right')
save(fig, 'index_pci.png')

# ---------------------------------------------------------------- RMI
rmi = np.asarray(climet.index.RMI(pre, et0, axis=0)).ravel()
fig, ax = plt.subplots(figsize=(9.2, 3.6))
ax.bar(x, rmi, width=1.0,
       color=[C_UP if v >= 0 else C_DOWN for v in rmi], linewidth=0)
ax.axhline(0, color='#444444', lw=0.8)
tk = [i for i in range(len(dates)) if months[i] == 1 and years[i] % 5 == 1]
ax.set_xticks(tk)
ax.set_xticklabels([str(years[i]) for i in tk], fontsize=8, rotation=0)
ax.set_xlim(0, len(rmi))
ax.set_ylabel('RMI  (P - ET0) / ET0')
ax.set_title('RMI — relative moisture index (1991-2020, Urumqi)\n'
             'red = moisture surplus, green = moisture deficit')
ax.text(0.005, 0.97, 'min %.4f (%s)    max %.4f (%s)'
        % (rmi.min(), dates[int(np.argmin(rmi))],
           rmi.max(), dates[int(np.argmax(rmi))]),
        transform=ax.transAxes, va='top', fontsize=8, color='#333333')
save(fig, 'index_rmi.png')

print('done')
