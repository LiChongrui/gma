# -*- coding: utf-8 -*-
"""探针10：CWDI 用法 + PAP/PCI/RMI 语义确认。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import csv

np.set_printoptions(precision=5, suppress=True)

with open(r'D:\github\gma\.vuepress\public\data\monthly_ERA5_1991-2020.csv',
          newline='', encoding='utf-8') as f:
    mrows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in mrows])
et0 = np.array([float(r['et0_fao']) for r in mrows])
pct = np.array([float(r['pre_pct']) for r in mrows])
dates = [r['date'] for r in mrows]

print('=== PAP ===')
pap = np.asarray(climet.index.PAP(pre, axis=0)).ravel()
print('gma  PAP[:6] :', pap[:6])
print('pre_pct[:6]  :', pct[:6])
print('(pct/100-1)  :', pct[:6] / 100 - 1)
print('maxdiff vs (pct/100-1):', np.abs(pap - (pct / 100 - 1)).max())

print()
print('=== PCI ===')
pci = np.asarray(climet.index.PCI(pre, axis=0)).ravel()
print('gma PCI[:14] :', pci[:14])
ann = []
for y in range(1991, 2021):
    p = pre[(y - 1991) * 12:(y - 1991) * 12 + 12]
    ann.append(100 * np.sum(p ** 2) / np.sum(p) ** 2)
print('年 PCI 计算值[:12]:', np.array(ann[:12]))
print('gma PCI[:12]     :', pci[:12])
print('maxdiff:', np.abs(pci[:12] - ann[:12]).max())

print()
print('=== RMI ===')
rmi = np.asarray(climet.index.RMI(pre, et0, axis=0)).ravel()
print('gma RMI[:6]      :', rmi[:6])
print('(P-ET0)/ET0 [:6] :', ((pre - et0) / et0)[:6])
print('maxdiff:', np.abs(rmi - (pre - et0) / et0).max())

print()
print('=== CWDI 用法排查 ===')
rng = np.random.default_rng(42)
p = rng.uniform(0, 10, 60)
for name, etc in (('常数2.0', np.full(60, 2.0)),
                  ('常数5.0', np.full(60, 5.0)),
                  ('线性', np.linspace(1, 5, 60)),
                  ('降水量量级', p * 2)):
    for n in (50, 60):
        try:
            r = np.asarray(climet.index.CWDI(p[:n], etc[:n], axis=0)).ravel()
            print(f'  {name:8s} n={n}: {r[:6]}')
        except Exception as e:
            print(f'  {name:8s} n={n}: ERR {type(e).__name__}: {e}')

print()
print('--- 2D 输入 (时间 x 站点) ---')
p2 = rng.uniform(0, 10, (60, 3))
e2 = rng.uniform(1, 6, (60, 3))
try:
    r = np.asarray(climet.index.CWDI(p2, e2, axis=0))
    print('  2D shape:', r.shape, r[:, 0][:6])
except Exception as e:
    print('  2D ERR', type(e).__name__, e)

print()
print('--- 累计形式 etc ---')
etc_cum = np.cumsum(np.full(60, 2.0))
try:
    r = np.asarray(climet.index.CWDI(p, etc_cum, axis=0)).ravel()
    print('  cum:', r[:6])
except Exception as e:
    print('  cum ERR', type(e).__name__, e)

print()
print('--- axis=1 / 不指定 axis ---')
try:
    r = np.asarray(climet.index.CWDI(p, np.full(60, 2.0))).ravel()
    print('  no axis:', r[:6])
except Exception as e:
    print('  no axis ERR', type(e).__name__, e)
