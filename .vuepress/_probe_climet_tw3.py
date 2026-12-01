# -*- coding: utf-8 -*-
"""探针4c：多点回归反推 Thornthwaite / Hargreaves 的确切表达式。"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import math

np.set_printoptions(precision=5, suppress=True)

def daylengths(lat):
    phi = math.radians(lat)
    doy = np.arange(1, 366)
    delta = 0.409 * np.sin(2 * np.pi * doy / 365 - 1.39)
    ws = np.arccos(np.clip(-np.tan(phi) * np.tan(delta), -1, 1))
    return 24 / np.pi * ws

MID = np.array([15, 46, 74, 105, 135, 166, 196, 227, 258, 288, 319, 349])

cases = {
    'warm': np.array([5., 8., 12., 17., 21., 25., 27., 26., 21., 15., 9., 5.]),
    'mild': np.array([2., 4., 8., 12., 16., 20., 22., 21., 17., 12., 6., 3.]),
    'cold': np.array([-8., -4., 2., 9., 14., 18., 20., 19., 13., 5., -2., -6.]),
    'hot':  np.array([12., 14., 18., 23., 27., 31., 33., 32., 28., 22., 16., 12.]),
}
rows = []
for name, t in cases.items():
    for lat in (34.6, 20.0, 0.0, -20.0):
        g = np.asarray(climet.et0.Thornthwaite(t, lat=lat, axis=0,
                                               start_year=2000, start_month=1)).ravel()
        N = daylengths(lat)[MID - 1]
        lam = 1 + math.sin(math.radians(lat) / 4)
        I = np.sum((np.maximum(t, 0) / 5) ** 1.514)
        for m in range(12):
            if g[m] > 0:
                rows.append((name, lat, m, t[m], g[m], I, N[m], lam))

# 模型1: PET = K * (10*T/I)^a * (N/lam)^b
X, y = [], []
for name, lat, m, T, PET, I, N, lam in rows:
    X.append([1.0, math.log(10 * T / I), math.log(N / lam)])
    y.append(math.log(PET))
X = np.array(X); y = np.array(y)
coef, *_ = np.linalg.lstsq(X, y, rcond=None)
pred = X @ coef
print('model K*(10T/I)^a*(N/lam)^b :  lnK=%.5f a=%.5f b=%.5f  maxresid=%.4f'
      % (coef[0], coef[1], coef[2], np.abs(pred - y).max()))
print('   K =', math.exp(coef[0]))

# 模型2: PET = K * (10*T/I)^a * N^b  (无 lambda)
X2 = np.array([[1.0, math.log(10 * r[3] / r[5]), math.log(r[6])] for r in rows])
coef2, *_ = np.linalg.lstsq(X2, y, rcond=None)
print('model K*(10T/I)^a*N^b       :  lnK=%.5f a=%.5f b=%.5f  maxresid=%.4f'
      % (coef2[0], coef2[1], coef2[2], np.abs(X2 @ coef2 - y).max()))

# 模型3: PET = K * (10*T/I)^a  (只有温度)
X3 = np.array([[1.0, math.log(10 * r[3] / r[5])] for r in rows])
coef3, *_ = np.linalg.lstsq(X3, y, rcond=None)
print('model K*(10T/I)^a           :  lnK=%.5f a=%.5f  maxresid=%.4f'
      % (coef3[0], coef3[1], np.abs(X3 @ coef3 - y).max()))

# 模型4: PET = K*(T/I)^a * (N/lam)^b, I 用 (T/5)^1.514
X4 = np.array([[1.0, math.log(r[3] / r[5]), math.log(r[6] / r[7])] for r in rows])
coef4, *_ = np.linalg.lstsq(X4, y, rcond=None)
print('model K*(T/I)^a*(N/lam)^b   :  lnK=%.5f a=%.5f b=%.5f  maxresid=%.4f'
      % (coef4[0], coef4[1], coef4[2], np.abs(X4 @ coef4 - y).max()))

# 模型5: PET = K*(T)^a*(N/lam)^b  无 I
X5 = np.array([[1.0, math.log(r[3]), math.log(r[6] / r[7])] for r in rows])
coef5, *_ = np.linalg.lstsq(X5, y, rcond=None)
print('model K*T^a*(N/lam)^b       :  lnK=%.5f a=%.5f b=%.5f  maxresid=%.4f'
      % (coef5[0], coef5[1], coef5[2], np.abs(X5 @ coef5 - y).max()))

print()
print('样例核对（mild, lat=34.6）:')
t = cases['mild']; lat = 34.6
g = np.asarray(climet.et0.Thornthwaite(t, lat=lat, axis=0, start_year=2000, start_month=1)).ravel()
N = daylengths(lat)[MID - 1]; lam = 1 + math.sin(math.radians(lat) / 4)
I = np.sum((np.maximum(t, 0) / 5) ** 1.514)
K = math.exp(coef[0]); a = coef[1]; b = coef[2]
pred = K * (10 * t / I) ** a * (N / lam) ** b
print('  gma :', g)
print('  fit :', pred)
print('  I   =', I, ' lam =', lam, ' N =', N)
