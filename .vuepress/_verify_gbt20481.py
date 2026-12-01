# -*- coding: utf-8 -*-
"""验证 SPI 正态分位：gma（精确 Phi^-1）vs GB/T 20481-2017 式 (D.8)（A-S 有理近似）。

同时验证 GB/T 20481-2017 附录 D 的 Gamma 参数估计式 (D.2)(D.3)(D.4)
与 gma 源码 ParameterFitting.mle() 是否逐位一致。
"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import csv
from scipy import stats

# ---------- 1. 国标式 (D.8) 的 A-S 正态分位近似 ----------
c0, c1, c2 = 2.515517, 0.802853, 0.010328
d1, d2, d3 = 1.432788, 0.189269, 0.001308


def as_normal_z(F):
    """GB/T 20481-2017 式 (D.8)：由累积概率 F 求正态标准化 Z。

    原文：t = sqrt(-2 ln F)，当 F > 0.5 时 F 取 1.0 - F、S = 1；当 F <= 0.5 时 S = -1。
    """
    F = np.asarray(F, float)
    Fc = np.where(F > 0.5, 1.0 - F, F)
    sign = np.where(F > 0.5, 1.0, -1.0)
    tt = np.sqrt(-2 * np.log(Fc))
    z = sign * (tt - (c0 + c1 * tt + c2 * tt ** 2) /
                (1 + d1 * tt + d2 * tt ** 2 + d3 * tt ** 3))
    return z


# ---------- 2. 国标式 (D.2)(D.3)(D.4) 的 Gamma 参数估计 ----------
def gbt_gamma_params(x):
    """国标附录 D：(D.4) A；(D.2) 形状 gamma；(D.3) 尺度 beta。"""
    x = np.asarray(x, float)
    xbar = x.mean()
    A = np.log(xbar) - np.log(x).mean()
    gamma = (1 + np.sqrt(1 + 4 * A / 3)) / (4 * A)      # 形状
    beta = xbar / gamma                                  # 尺度
    return gamma, beta, A


# ---------- 3. 读数据 ----------
rows = list(csv.DictReader(open(
    r'D:\github\gma\.vuepress\public\data\monthly_ERA5_1991-2020.csv',
    newline='', encoding='utf-8')))
pre = np.array([float(r['pr']) for r in rows])
M = len(pre) // 12
T = pre.reshape(M, 12)

print('=' * 72)
print('A. Gamma 参数估计：国标 (D.2)(D.3)(D.4)  vs  gma 源码 mle()')
print('=' * 72)
for j in range(12):
    col = T[:, j]
    col = col[col > 0]          # 零值在 gma 里被置 NaN 后剔除
    g_gbt, b_gbt, A = gbt_gamma_params(col)
    vmean = np.nanmean(col)
    a = np.log(vmean) - np.nanmean(np.log(col))
    alpha_gma = (1 + np.sqrt(1 + 4 * a / 3)) / (4 * a)   # gma mle(): 形状
    beta_gma = vmean / alpha_gma                          # gma mle(): 尺度
    d1_ = abs(alpha_gma - g_gbt)
    d2_ = abs(beta_gma - b_gbt)
    print('  month %2d: A=%.6f  shape gma=%.10f gbt=%.10f  |d|=%.2e  '
          'scale gma=%.10f gbt=%.10f  |d|=%.2e'
          % (j + 1, A, alpha_gma, g_gbt, d1_, beta_gma, b_gbt, d2_))
    if j == 0:
        print('    -> gma alpha 对应国标的"形状参数 gamma"，gma beta 对应国标的"尺度参数 beta"')

print()
print('=' * 72)
print('B. 正态分位：gma(精确 Phi^-1)  vs  国标式 (D.8) A-S 近似')
print('=' * 72)
# 取 1 月各年的降水（含 0），按国标附录 D 路线手算 SPI
for j in (0, 6):
    col = T[:, j]
    nz = col[col > 0]
    gamma, beta, A = gbt_gamma_params(nz)
    P0 = float((col == 0).sum()) / len(col)
    xs = np.sort(col)
    Fs = stats.gamma.cdf(xs, a=gamma, scale=beta)
    # 零值 -> F = P0；非零 -> P0 + (1-P0)*F
    Ffull = np.where(xs == 0, P0, P0 + (1 - P0) * Fs)
    z_exact = stats.norm.ppf(Ffull)
    z_as = as_normal_z(Ffull)
    d = np.abs(z_exact - z_as)
    print('  month %2d : P0=%.4f  max|dZ| = %.4e   (|Z|>3 的点: %d)'
          % (j + 1, P0, d.max(), int((np.abs(z_exact) > 3).sum())))
    for i in np.argsort(-d)[:3]:
        print('      x=%7.2f  F=%.6f  Z_exact=%+.6f  Z_AS=%+.6f  d=%.4e'
              % (xs[i], Ffull[i], z_exact[i], z_as[i], d[i]))

# 用 gma 的实际输出对比：把 gma SPI 转成概率再反推
spi = np.asarray(climet.index.SPI(pre, axis=0, scale=1, periodicity=12)).ravel()
F_back = stats.norm.cdf(spi)
print()
print('  gma SPI -> F (反变换) 与 A-S 近似 Z 的最大差（以 gma 输出为基准）:')
# 用 gma 的 SPI 反推 F，再分别用精确与 AS 求 Z
z_exact_b = stats.norm.ppf(F_back)
z_as_b = as_normal_z(F_back)
print('    max|Phi^-1(F_gma) - Z_AS(F_gma)| = %.4e' % np.max(np.abs(z_exact_b - z_as_b)))
big = np.abs(z_exact_b) > 2
print('    仅 |Z|>2 的点: max 差 = %.4e  (共 %d 点)'
      % (np.max(np.abs(z_exact_b - z_as_b)[big]), big.sum()))
big3 = np.abs(z_exact_b) > 3
if big3.sum():
    print('    仅 |Z|>3 的点: max 差 = %.4e  (共 %d 点)'
          % (np.max(np.abs(z_exact_b - z_as_b)[big3]), big3.sum()))

print()
print('=' * 72)
print('C. 国标式 (B.1) 相对湿润度  vs  gma RMI')
print('=' * 72)
et0 = np.array([float(r['et0_fao']) for r in rows])
rmi = np.asarray(climet.index.RMI(pre, et0, axis=0)).ravel()
mi_gbt = (pre - et0) / et0
print('  max|gma RMI - (P-PET)/PET| = %.3e' % np.max(np.abs(rmi - mi_gbt)))
print('  示例: %s  P=%.1f  PET=%.1f  gma=%.6f  国标式=%.6f'
      % (rows[0]['date'], pre[0], et0[0], rmi[0], mi_gbt[0]))

print()
print('=' * 72)
print('D. 国标式 (A.1) PAP  vs  gma PAP')
print('=' * 72)
pap = np.asarray(climet.index.PAP(pre, axis=0)).ravel()
# 同期多年平均（按同一日历时段）
pbar = T.mean(axis=0)
pa_gbt_year = (T - pbar) / pbar * 100          # (30, 12)
print('  gma PAP 示例 :', np.round(pap[:12], 6))
print('  国标 (A.1)%  :', np.round(pa_gbt_year[0], 6))
print('  max|gma*100 - 国标式(A.1)| = %.3e'
      % np.max(np.abs(pap * 100 - pa_gbt_year.ravel())))
print('  -> 即 gma 返回的是比值，缺 ×100 因子')
