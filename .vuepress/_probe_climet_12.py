# -*- coding: utf-8 -*-
"""探针12：验证 Buishand 4 法 / SNHT / Pettitt p 值 / PenmanMonteith 的 Rs 反推。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import math
import csv

np.set_printoptions(precision=6, suppress=True)

# ---------------- Buishand ----------------
print('=== Buishand ===')
x = np.concatenate([np.arange(30, dtype=float), np.arange(30, 60, dtype=float) + 12])
for m in ('Q', 'Range', 'LL Ration', 'U'):
    res = climet.diagnosis.Buishand(x, axis=0, method=m)
    print(f'  method={m:10s} -> {res}')

n = len(x)
xb = x.mean()
S = np.cumsum(x - xb)
k = np.arange(1, n + 1)
Q = np.max(np.abs(S)) / math.sqrt(n)
R = (S.max() - S.min()) / math.sqrt(n)
LL = np.max(np.abs(np.cumsum(x - xb) / k ** 2))
U1 = np.max(np.abs((n - 2 * k) * S / (k * (n - k))))
U2 = np.max(np.abs(((n - 2 * k) * S) / (k * (n - k))))
print('  候选: Q=%.6f R=%.6f LL=%.6f U=%.6f' % (Q, R, LL, U1))
print('  S 序列:', S)

# ---------------- SNHT ----------------
print()
print('=== SNHT ===')
res = climet.diagnosis.SNHT(x, axis=0)
print('  gma:', res)
n = len(x)
xm = x.mean()
den = np.sum((x - xm) ** 2 / xm)
best = None
for kk in range(1, n):
    x1, x2 = x[:kk], x[kk:]
    m1, m2 = x1.mean(), x2.mean()
    t = (np.sum((x1 - m1) ** 2 / m1) + np.sum((x2 - m2) ** 2 / m2)) / den
    if best is None or t > best[1]:
        best = (kk, t)
print('  候选最大 T = %.6f at k=%d' % (best[1], best[0]))

# ---------------- Pettitt p ----------------
print()
print('=== Pettitt ===')
res = climet.diagnosis.Pettitt(x, axis=0)
print('  gma:', res)
n = len(x)
U = np.zeros(n)
for i in range(n):
    for j in range(i + 1, n):
        U[i] += np.sign(x[j] - x[i])
kstar = int(np.argmax(np.abs(U))) + 1
Umax = np.abs(U).max()
print('  候选 U=%.1f k*=%d  p(2exp(-6U^2/n^3))=%.6f' % (Umax, kstar, 2 * math.exp(-6 * Umax ** 2 / n ** 3)))

# ---------------- PenmanMonteith: 反推 Rs ----------------
print()
print('=== PenmanMonteith Rs 反推 ===')
with open(r'D:\github\gma\.vuepress\public\data\daily_ERA5_1991-2020.csv',
          newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
dates = [r['date'] for r in rows]
prs = np.array([float(r['pres']) for r in rows])
win = np.array([float(r['wind']) for r in rows])
tmax = np.array([float(r['tmax']) for r in rows])
tmin = np.array([float(r['tmin']) for r in rows])
rhu = np.array([float(r['rh']) for r in rows])
ssh = np.array([float(r['ssh']) for r in rows])
srad = np.array([float(r['srad']) for r in rows])
import datetime
doy = np.array([datetime.date(int(d[:4]), int(d[5:7]), int(d[8:10])).timetuple().tm_yday for d in dates])
lat, ele = 43.8256, 836.0

pm = np.asarray(climet.et0.PenmanMonteith(prs, win, tmax, tmin, rhu, ssh, lat, doy, ele)).ravel()


def pm_calc(rs, G=0.0):
    Tmean = (tmax + tmin) / 2
    es_t = lambda T: 0.6108 * np.exp(17.27 * T / (T + 237.3))
    es = (es_t(tmax) + es_t(tmin)) / 2
    ea = rhu / 100.0 * es_t(Tmean)
    delta = 4098 * es / (Tmean + 273.16) ** 2
    gamma = 0.665e-3 * prs
    Rns = (1 - 0.23) * rs
    Rnl = (0.34 - 0.14 * np.sqrt(ea)) * 4.903e-9 * (Tmean + 273.16) ** 4 * (0.34 + 0.14 * np.sqrt(ea))
    Rn = Rns - Rnl
    num = 0.408 * delta * (Rn - G) + gamma * (900 / (Tmean + 273)) * win * (es - ea)
    den = delta + gamma * (1 + 0.34 * win)
    return num / den


# 假设 1: Rs = Angstrom (0.75 + 0.25*ssh/N) * Ra ; 假设 2: Rs 用 ERA5 实测 ; 假设 3: Rs = Rso
d = np.arange(1, 367)
phi = math.radians(lat)
delta_s = 0.409 * np.sin(2 * np.pi * d / 365 - 1.39)
ws = np.arccos(np.clip(-np.tan(phi) * np.tan(delta_s), -1, 1))
Ra = (24 * 60 / math.pi) * 0.0820 * (1 + 0.033 * np.cos(2 * np.pi * d / 365)) * (
    ws * np.sin(phi) * np.sin(delta_s) + np.cos(phi) * np.cos(delta_s) * np.sin(ws))
Ra_d = Ra[doy - 1]
Rso = (0.75 + 2e-5 * ele) * Ra_d
N_h = np.clip(ssh, 0, 24)
for label, rs in (('Angstrom (0.75+0.25ssh/N)*Ra', (0.75 + 0.25 * N_h / 12.0) * Ra_d),
                  ('ERA5 实测 Rs', srad),
                  ('Rso', Rso),
                  ('ssh*0.408*Ra/... ', ssh * 0.408 * Ra_d / 12)):
    p = pm_calc(rs)
    ok = np.isfinite(p) & np.isfinite(pm)
    print(f'  {label:32s} corr={np.corrcoef(p[ok], pm[ok])[0,1]:.6f} '
          f'bias={(p[ok]-pm[ok]).mean():.5f} rmse={np.sqrt(((p[ok]-pm[ok])**2).mean()):.5f}')

# 用 ERA5 的 et0_fao 比较
et0_fao = np.array([float(r['et0_fao']) for r in rows])
p = pm_calc(srad)
ok = np.isfinite(p) & np.isfinite(et0_fao)
print('  自算PM(ERA5 Rs) vs ERA5 et0_fao: corr=%.6f bias=%.5f' %
      (np.corrcoef(p[ok], et0_fao[ok])[0, 1], (p[ok] - et0_fao[ok]).mean()))
