# -*- coding: utf-8 -*-
"""
复核 climet 文档中标注的"实现与文献差异"。

对每一条差异：
  1) 用 gma 3.0.4.1 实测输出
  2) 用文献公式手算
  3) 逐位比对，给出最大绝对偏差
输出可直接写进文档的结论。
"""
import sys, os
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import climet
import numpy as np
import csv

SEP = '=' * 78


def load_monthly():
    p = r'D:\github\gma\.vuepress\public\data\monthly_ERA5_1991-2020.csv'
    with open(p, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    pr = np.array([float(r['pr']) for r in rows])
    et0 = np.array([float(r['et0_fao']) for r in rows])
    dates = [r['date'] for r in rows]
    return pr, et0, dates


def load_daily():
    p = r'D:\github\gma\.vuepress\public\data\daily_ERA5_1991-2020.csv'
    with open(p, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    out = {}
    for k in ('tmax', 'tmin', 'tmean', 'wind', 'rh', 'pres', 'ssh', 'srad', 'et0_fao'):
        out[k] = np.array([float(r[k]) for r in rows])
    return out, rows


# ============================================================ 1. dr
def sec_dr():
    print(SEP); print('1. earth_sun_relative_distance  vs  FAO-56 Eq.23'); print(SEP)
    days = np.arange(1, 366)
    g = np.asarray(climet.astronomy.earth_sun_relative_distance(days)).ravel()
    fao = 1.0 + 0.033 * np.cos(2 * np.pi * days / 365.0)      # FAO-56 Eq.23
    rec = 1.0 / fao                                           # 候选：倒数

    print('  gma(1)   = %.9f' % g[0])
    print('  FAO(1)   = %.9f   (dr 最大应在年初)' % fao[0])
    print('  1/FAO(1) = %.9f' % rec[0])
    print('  max|gma - FAO|      = %.3e' % np.abs(g - fao).max())
    print('  max|gma - 1/FAO|    = %.3e   <-- 若为 1e-12 量级则说明 gma 返回的是倒数'
          % np.abs(g - rec).max())
    print('  gma  min %.6f @ J=%d   max %.6f @ J=%d'
          % (g.min(), days[g.argmin()], g.max(), days[g.argmax()]))
    print('  FAO  min %.6f @ J=%d   max %.6f @ J=%d'
          % (fao.min(), days[fao.argmin()], fao.max(), days[fao.argmax()]))
    print('  => gma * FAO == 1 ?  max|gma*FAO-1| = %.3e'
          % np.abs(g * fao - 1).max())
    # 拟合：A + B cos(2pi J/365)
    A = np.column_stack([np.ones_like(days, dtype=float),
                         np.cos(2 * np.pi * days / 365.0)])
    coef, *_ = np.linalg.lstsq(A, g, rcond=None)
    print('  直接拟合 gma ~ a + b*cos(2piJ/365):  a = %.6f  b = %.6f  (残差 %.2e)'
          % (coef[0], coef[1], np.abs(A @ coef - g).max()))
    print()


# ============================================================ 2. Ra
def sec_ra():
    print(SEP); print('2. solar_radiation_flux_oa  vs  FAO-56 Eq.21'); print(SEP)
    lat = 43.8256
    Gsc = 0.0820
    phi = np.radians(lat)
    for J in (1, 80, 172, 266, 355):
        ra_g = float(np.asarray(
            climet.astronomy.solar_radiation_flux_oa(J, lat)).ravel()[0])
        decl = float(np.asarray(climet.astronomy.declination(J)).ravel()[0])
        ws = float(np.asarray(climet.astronomy.time_angle(J, lat)).ravel()[0])
        dr_fao = 1.0 + 0.033 * np.cos(2 * np.pi * J / 365.0)
        dr_gma = float(np.asarray(
            climet.astronomy.earth_sun_relative_distance(J)).ravel()[0])
        def ra(dr):
            return (24 * 60 / np.pi) * Gsc * dr * (ws * np.sin(phi) * np.sin(decl)
                                                   + np.cos(phi) * np.cos(decl) * np.sin(ws))
        r_fao = ra(dr_fao)
        r_gma = ra(dr_gma)
        print('  J=%3d  gma_Ra=%.6f | FAO(Eq.21,dr_fao)=%.6f (d=%.2e) | 用 gma 的 dr=%.6f (d=%.2e)'
              % (J, ra_g, r_fao, abs(ra_g - r_fao), r_gma, abs(ra_g - r_gma)))
    print('  => solar_radiation_flux_oa 内部用的是 FAO-56 正确 dr（与其自身 dr 函数相反）')
    print()


# ============================================================ 3. Hargreaves
def sec_hargreaves():
    print(SEP); print('3. et0.Hargreaves  vs  FAO-56 Eq.52 / Hargreaves&Samani(1985)'); print(SEP)
    d, rows = load_daily()
    tmax, tmin = d['tmax'], d['tmin']
    n = 365
    lat = 43.8256
    et0 = np.asarray(climet.et0.Hargreaves(
        tmax[:n], tmin[:n], lat=lat, axis=0,
        start_year=1991, start_day_of_year=1)).ravel()

    days = np.arange(1, n + 1)
    ra_g = np.asarray(climet.astronomy.solar_radiation_flux_oa(days, lat)).ravel()
    phi = np.radians(lat)
    Gsc = 0.0820
    dr_fao = 1.0 + 0.033 * np.cos(2 * np.pi * days / 365.0)
    decl = np.asarray(climet.astronomy.declination(days)).ravel()
    ws = np.asarray(climet.astronomy.time_angle(days, lat)).ravel()

    def ra_manual(dr):
        return (24 * 60 / np.pi) * Gsc * dr * (ws * np.sin(phi) * np.sin(decl)
                                               + np.cos(phi) * np.cos(decl) * np.sin(ws))
    ra_fao = ra_manual(dr_fao)

    tmean = (tmax[:n] + tmin[:n]) / 2.0
    rng = tmax[:n] - tmin[:n]
    shape = (tmean + 17.8) * rng ** 0.408

    for name, ra in (('Ra=gma solar_radiation_flux_oa', ra_g),
                     ('Ra=FAO Eq.21 (dr_fao)', ra_fao)):
        c = et0 / (shape * ra)
        print('  用 %-28s 有效系数: min %.8f  max %.8f  mean %.8f'
              % (name, c.min(), c.max(), c.mean()))
        print('      与 FAO 0.0023 之比 = %.6f' % (c.mean() / 0.0023))
    # 是否内部用了 gma 的（倒数）dr
    dr_gma = 1.0 / dr_fao
    ra_gdr = ra_manual(dr_gma)
    c2 = et0 / (shape * ra_gdr)
    print('  用 %-28s 有效系数: min %.8f  max %.8f  mean %.8f'
          % ('Ra=Eq.21 但 dr 取 gma 倒数', c2.min(), c2.max(), c2.mean()))
    print('  0.0023/0.00115 = %.4f ; 0.00116/0.0023 = %.4f' % (0.0023 / 0.00115, 0.00116 / 0.0023))
    # 半日因子?
    print('  ET0/FAO式(0.0023, Ra_fao) 比值: min %.4f max %.4f mean %.4f'
          % ((et0 / (0.0023 * shape * ra_fao)).min(),
             (et0 / (0.0023 * shape * ra_fao)).max(),
             (et0 / (0.0023 * shape * ra_fao)).mean()))
    # 与 ERA5 官方 FAO-56 ET0 的对比
    era = d['et0_fao'][:n]
    print('  vs ERA5 官方 FAO-56 ET0:  gma Hargreaves 均值 %.4f, ERA5 均值 %.4f, 比值 %.4f'
          % (et0.mean(), era.mean(), et0.mean() / era.mean()))
    print('  相关系数 %.4f' % np.corrcoef(et0, era)[0, 1])
    # PenmanMonteith 同日对比
    pm = np.asarray(climet.et0.PenmanMonteith(
        d['pres'][:n], d['wind'][:n], d['tmax'][:n], d['tmin'][:n],
        d['rh'][:n], d['ssh'][:n], lat, days, 836.0)).ravel()
    print('  vs gma PenmanMonteith 同日: Hargreaves %.4f, PM %.4f, 比值 %.4f, 相关 %.4f'
          % (et0.mean(), pm.mean(), et0.mean() / pm.mean(), np.corrcoef(et0, pm)[0, 1]))
    print()


# ============================================================ 4. Buishand
def sec_buishand():
    print(SEP); print('4. diagnosis.Buishand  四种方法的实际公式反推'); print(SEP)
    pr, et0, dates = load_monthly()
    n = len(pr)
    xbar = pr.mean()
    S = np.concatenate([[0.0], np.cumsum(pr - xbar)])          # S_0..S_n
    sd_pop = np.sqrt(((pr - xbar) ** 2).sum() / n)              # 总体标准差
    ss = np.sqrt(((pr - xbar) ** 2).sum())                      # sqrt(SS)

    res = {m: climet.diagnosis.Buishand(pr, axis=0, method=m) for m in
           ('Q', 'Range', 'LL Ration', 'U')}
    for m, r in res.items():
        print('  %-10s -> field=%-4s value=%.9f  loc=%d' % (m, r._fields[0], getattr(r, r._fields[0]), r.loc))
    print()

    # --- Q 候选
    print('  [Q] 候选公式比对')
    cands = {
        'max|S_k| / sqrt(sum(x-xbar)^2)': np.abs(S).max() / ss,
        'max|S_k| / sqrt(n)': np.abs(S).max() / np.sqrt(n),
        'max|S_k| / (sd_pop * sqrt(n))  [= WMO 归一化]': np.abs(S).max() / (sd_pop * np.sqrt(n)),
        'max|S_k| / (sd_pop * sqrt(n-1))': np.abs(S).max() / (sd_pop * np.sqrt(n - 1)),
        'max|S_k| / sd_sample': np.abs(S).max() / np.sqrt(((pr - xbar) ** 2).sum() / (n - 1)),
    }
    v = getattr(res['Q'], res['Q']._fields[0])
    for k, val in cands.items():
        print('      %-50s = %.9f   |diff|=%.2e' % (k, val, abs(val - v)))
    print()

    # --- Range 候选
    print('  [Range] 候选公式比对')
    v = getattr(res['Range'], res['Range']._fields[0])
    cands = {
        '(maxS - minS) / sqrt(sum(x-xbar)^2)': (S.max() - S.min()) / ss,
        '(maxS - minS) / sqrt(n)': (S.max() - S.min()) / np.sqrt(n),
        '(maxS - minS) / (sd_pop * sqrt(n))': (S.max() - S.min()) / (sd_pop * np.sqrt(n)),
    }
    for k, val in cands.items():
        print('      %-50s = %.9f   |diff|=%.2e' % (k, val, abs(val - v)))
    print()

    # --- LL Ration 候选
    print('  [LL Ration] 候选公式比对')
    v = getattr(res['LL Ration'], res['LL Ration']._fields[0])
    k_ = np.arange(1, n + 1)
    SS = np.abs(S)
    cands = {
        'max_k |S_k| / k^2': (SS[1:] / k_ ** 2).max(),
        'max_k |S_k| / (k*sqrt(n))': (SS[1:] / (k_ * np.sqrt(n))).max(),
        'max_k |S_k| / sqrt(n) / k': (SS[1:] / np.sqrt(n) / k_).max(),
        'max_k |S_k| / k': (SS[1:] / k_).max(),
        'max_k |S_k|/k^2 * sqrt(n)': (SS[1:] / k_ ** 2 * np.sqrt(n)).max(),
        'max_k |S_k| / sqrt(sum(x-xbar)^2) / k': (SS[1:] / ss / k_).max(),
        'max_k |S_k| / sqrt(sum(x-xbar)^2) / k^2': (SS[1:] / ss / k_ ** 2).max(),
        'max_k |S_k|/(k(n-k))': (SS[1:] / (k_ * (n - k_))).max(),
        'max_k |(1/k^2) sum_{i<=k} S_i|': np.abs(np.cumsum(S[1:]) / k_ ** 2).max(),
        'max_k |S_k| * (n-k)/k / n': (SS[1:] * (n - k_) / k_ / n).max(),
    }
    for k, val in sorted(cands.items(), key=lambda kv: abs(kv[1] - v)):
        print('      %-52s = %.9f   |diff|=%.2e' % (k, val, abs(val - v)))
    print()

    # --- U 候选
    print('  [U] 候选公式比对')
    v = getattr(res['U'], res['U']._fields[0])
    S1 = S[1:]                                     # S_1..S_n
    cands = {
        'max_k |(n-2k) S_k / (k(n-k))|': (np.abs((n - 2 * k_) * S1 / (k_ * (n - k_)))).max(),
        'max_k |(n-2k) S_k / (k(n-k))| / sqrt(n)': (np.abs((n - 2 * k_) * S1 / (k_ * (n - k_))) / np.sqrt(n)).max(),
        'max_k |(n-2k) S_k / (k(n-k))| * sqrt(n)': (np.abs((n - 2 * k_) * S1 / (k_ * (n - k_))) * np.sqrt(n)).max(),
        'max_k |(n-2k) S_k| / (k(n-k)) / sqrt(sum)': (np.abs((n - 2 * k_) * S1) / (k_ * (n - k_)) / ss).max(),
        'max_k |S_k| * |n-2k| / k': (SS[1:] * np.abs(n - 2 * k_) / k_).max(),
        'max_k |S_k| * |n-2k| / (k*n)': (SS[1:] * np.abs(n - 2 * k_) / (k_ * n)).max(),
        'max_k |S_k| * |n-2k| / (k(n-k)) / sqrt(n)': (SS[1:] * np.abs(n - 2 * k_) / (k_ * (n - k_)) / np.sqrt(n)).max(),
    }
    for k, val in sorted(cands.items(), key=lambda kv: abs(kv[1] - v)):
        print('      %-52s = %.9f   |diff|=%.2e' % (k, val, abs(val - v)))
    print()
    # 跨案例验证最佳候选
    print('  跨案例验证（3 个构造序列 + ERA5）：')
    rng = np.random.default_rng(42)
    cases = {
        'ERA5 月降水(360)': pr,
        '阶跃序列': np.concatenate([np.full(100, 10.0), np.full(100, 20.0)]),
        '线性趋势': np.arange(200) * 1.0 + 50,
        '随机游走': np.cumsum(rng.normal(0, 1, 150)),
    }
    for nm, arr in cases.items():
        a = np.asarray(arr, dtype=float)
        N = len(a)
        xb = a.mean()
        Sk = np.concatenate([[0.0], np.cumsum(a - xb)])
        SSr = np.sqrt(((a - xb) ** 2).sum())
        kk = np.arange(1, N + 1)
        row = []
        for m in ('Q', 'Range', 'LL Ration', 'U'):
            rr = climet.diagnosis.Buishand(a, axis=0, method=m)
            vv = getattr(rr, rr._fields[0])
            if m == 'Q':
                cand = np.abs(Sk).max() / SSr
            elif m == 'Range':
                cand = (Sk.max() - Sk.min()) / SSr
            elif m == 'LL Ration':
                cand = (np.abs(Sk[1:]) / kk ** 2).max()
            else:
                cand = (np.abs((N - 2 * kk) * Sk[1:] / (kk * (N - kk)))).max()
            row.append('%s:%.6f/%.6f(%s)' % (m[:2], vv, cand, 'OK' if abs(vv - cand) < 1e-8 else 'NO'))
        print('    %-18s %s' % (nm, '  '.join(row)))
    print()


# ============================================================ 5. SNHT
def sec_snht():
    print(SEP); print('5. diagnosis.SNHT  与 Alexandersson(1986) 标准式比对'); print(SEP)
    pr, et0, dates = load_monthly()
    n = len(pr)
    res = climet.diagnosis.SNHT(pr, axis=0)
    print('  gma: MAXT=%.9f  loc=%d (%s)' % (res.MAXT, res.loc, dates[res.loc - 1]))
    xbar = pr.mean()
    s_pop = pr.std(ddof=0)
    s_sam = pr.std(ddof=1)
    z_pop = (pr - xbar) / s_pop
    z_sam = (pr - xbar) / s_sam
    for nm, z in (('z 用总体标准差(ddof=0)', z_pop), ('z 用样本标准差(ddof=1)', z_sam)):
        T = []
        for k in range(1, n):
            z1 = z[:k].mean()
            z2 = z[k:].mean()
            T.append(k * z1 ** 2 + (n - k) * z2 ** 2)
        T = np.array(T)
        print('  Alexandersson 标准式 T=k*z1^2+(n-k)*z2^2  [%s]: max=%.9f @ k=%d  |diff|=%.3e'
              % (nm, T.max(), T.argmax() + 1, abs(T.max() - res.MAXT)))
    # 文档当前写的"比值口径"公式
    T = []
    for k in range(1, n):
        x1 = pr[:k].mean(); x2 = pr[k:].mean()
        num = ((pr[:k] - x1) ** 2).sum() / x1 + ((pr[k:] - x2) ** 2).sum() / x2
        den = ((pr - xbar) ** 2).sum() / xbar
        T.append(num / den)
    T = np.array(T)
    print('  文档现写的方差比式 T=(SS1/x1+SS2/x2)/(SS/x): max=%.9f @ k=%d   <-- 与 gma 差 %.3e'
          % (T.max(), T.argmax() + 1, abs(T.max() - res.MAXT)))
    # 其他候选
    print('  其它候选：')
    for nm, f in (
        ('(n-1)*max_k [ k*z1^2+(n-k)*z2^2 ]/n', lambda: (n - 1) / n * max(
            k * (z_pop[:k].mean() ** 2) + (n - k) * (z_pop[k:].mean() ** 2) for k in range(1, n))),
        ('max_k [ (n-1)*k*(n-k)/n^2 * (x1-x2)^2/var ]', lambda: max(
            (n - 1) * k * (n - k) / n ** 2 * (pr[:k].mean() - pr[k:].mean()) ** 2 / s_pop ** 2
            for k in range(1, n))),
    ):
        try:
            print('      %-46s = %.9f' % (nm, f()))
        except Exception as e:
            print('      %-46s ERR %s' % (nm, e))
    # 跨案例
    print('  跨案例验证 Alexandersson 标准式(z ddof=1)：')
    rng = np.random.default_rng(7)
    for nm, arr in (('ERA5 月降水', pr),
                    ('阶跃', np.concatenate([np.full(100, 10.0), np.full(100, 20.0)])),
                    ('随机', rng.normal(10, 3, 200))):
        a = np.asarray(arr, float); N = len(a)
        rr = climet.diagnosis.SNHT(a, axis=0)
        z = (a - a.mean()) / a.std(ddof=1)
        TT = np.array([k * z[:k].mean() ** 2 + (N - k) * z[k:].mean() ** 2 for k in range(1, N)])
        print('    %-14s gma MAXT=%.9f loc=%d | 标准式 max=%.9f @k=%d  |diff|=%.2e'
              % (nm, rr.MAXT, rr.loc, TT.max(), TT.argmax() + 1, abs(TT.max() - rr.MAXT)))
    print()


# ============================================================ 6. Pettitt
def sec_pettitt():
    print(SEP); print('6. diagnosis.Pettitt  与 Pettitt(1979) 比对'); print(SEP)
    pr, et0, dates = load_monthly()
    n = len(pr)
    res = climet.diagnosis.Pettitt(pr, axis=0)
    print('  gma: u_max=%.9f loc=%d p=%.6g' % (res.u_max, res.loc, res.p))
    U = []
    for k in range(1, n):
        u = np.sum(np.sign(pr[k:][:, None] - pr[:k][None, :]))
        U.append(u)
    U = np.array(U)
    print('  标准 U_k = sum_{i<=k<j} sign(x_j-x_i):  max|U|=%.9f @ k=%d |diff|=%.3e'
          % (np.abs(U).max(), np.abs(U).argmax() + 1, abs(np.abs(U).max() - res.u_max)))
    p_approx = 2 * np.exp(-6 * res.u_max ** 2 / n ** 3)
    print('  p 近似式 2*exp(-6U^2/n^3) = %.6g   (gma p=%.6g, 比值 %.3f)'
          % (p_approx, res.p, res.p / p_approx))
    # 精确 p：P(|U|>=u)
    from math import comb
    def p_exact(u):
        # 近似用正态：U ~ N(n(n-1)/4, n(n-1)(2n+5)/18)
        mu = n * (n - 1) / 4.0
        sd = np.sqrt(n * (n - 1) * (2 * n + 5) / 18.0)
        from scipy.stats import norm
        return 2 * (1 - norm.cdf((u - mu) / sd))
    try:
        pe = p_exact(res.u_max)
        print('  p 正态精确近似 = %.6g  (gma p=%.6g)' % (pe, res.p))
    except Exception as e:
        print('  (scipy 不可用: %s)' % e)
    print()


# ============================================================ 7. MannKendall
def sec_mk():
    print(SEP); print('7. diagnosis.MannKendall  与 Mann(1945)/Kendall(1975) 比对'); print(SEP)
    pr, et0, dates = load_monthly()
    n = len(pr)
    res = climet.diagnosis.MannKendall(pr, axis=0)
    print('  gma:', res)
    S = 0
    for i in range(n - 1):
        for j in range(i + 1, n):
            S += np.sign(pr[j] - pr[i])
    varS = n * (n - 1) * (2 * n + 5) / 18.0
    Z = (S - 1) / np.sqrt(varS) if S > 0 else (0 if S == 0 else (S + 1) / np.sqrt(varS))
    print('  手算 S=%.0f  Var(S)=%.4f  Z=%.9f' % (S, varS, Z))
    print()


# ============================================================ 8. index
def sec_index():
    print(SEP); print('8. index.* 各指数的实现核对'); print(SEP)
    pr, et0, dates = load_monthly()
    n = len(pr)
    # PAP
    pap = np.asarray(climet.index.PAP(pr, axis=0)).ravel()
    yrs = np.array([int(d[:4]) for d in dates])
    mons = np.array([int(d[5:7]) for d in dates])
    mean_by_month = np.array([pr[mons == m].mean() for m in range(1, 13)])
    exp_pap = (pr - mean_by_month[mons - 1]) / mean_by_month[mons - 1]
    print('  PAP: gma[0]=%.9f 手算=%.9f |diff|=%.3e' % (pap[0], exp_pap[0], abs(pap[0] - exp_pap[0])))
    print('       最大偏差 %.3e  (是否 ×100: %s)' % (np.abs(pap - exp_pap).max(),
                                                    np.abs(pap * 100 - exp_pap).max() < 1e-9))
    # PCI
    pci = np.asarray(climet.index.PCI(pr, axis=0)).ravel()
    pci_exp = np.array([ (pr[yrs == y] ** 2).sum() / pr[yrs == y].sum() ** 2 for y in np.unique(yrs)])
    print('  PCI: gma[0]=%.9f 手算=%.9f |diff|=%.3e  (是否 ×100: %s)'
          % (pci[0], pci_exp[0], abs(pci[0] - pci_exp[0]),
             np.abs(pci * 100 - pci_exp).max() < 1e-9))
    # RMI
    rmi = np.asarray(climet.index.RMI(pr, et0, axis=0)).ravel()
    rmi_exp = (pr - et0) / et0
    print('  RMI: gma[0]=%.9f 手算=%.9f |diff|=%.3e' % (rmi[0], rmi_exp[0], abs(rmi[0] - rmi_exp[0])))
    # SPI / SPEI
    spi = np.asarray(climet.index.SPI(pr, axis=0)).ravel()
    print('  SPI: mean=%.6f std=%.6f  nan=%d' % (np.nanmean(spi), np.nanstd(spi), np.isnan(spi).sum()))
    sp = np.asarray(climet.index.SPEI(pr, et0, axis=0)).ravel()
    print('  SPEI: mean=%.6f std=%.6f  nan=%d' % (np.nanmean(sp), np.nanstd(sp), np.isnan(sp).sum()))
    # SWAP 权重反推
    print('  SWAP 权重反推：')
    import inspect
    print('   ', inspect.signature(climet.index.SWAP))
    # CWDI
    print('  CWDI:', inspect.signature(climet.index.CWDI))
    print()


# ============================================================ 9. Thornthwaite
def sec_tw():
    print(SEP); print('9. et0.Thornthwaite  与 Thornthwaite(1948) 比对'); print(SEP)
    pr, et0, dates = load_monthly()
    tmean = np.array([float(d) for d in []])
    d, rows = load_daily()
    # 用日数据算月均温
    dm = []
    for y in range(1991, 2021):
        for m in range(1, 13):
            sel = [r for r in rows if r['date'][:4] == str(y) and int(r['date'][5:7]) == m]
            dm.append(np.mean([float(r['tmean']) for r in sel]))
    dm = np.array(dm)
    pet = np.asarray(climet.et0.Thornthwaite(dm, axis=0)).ravel()
    # 标准 Thornthwaite (1948)
    Tm = np.maximum(dm, 0.0)
    I = np.sum((Tm / 5.0) ** 1.514)
    a = (6.75e-7) * I ** 3.27 + 0.76
    L = 12.0
    N = np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31] * 30)
    N = N[:len(dm)]
    pet_std = 1.6 * (L / 12.0) * (N / 30.0) * (10.0 * Tm / I) ** a
    print('  Thornthwaite 1948 标准式 vs gma: 比值 min %.4f max %.4f mean %.4f'
          % ((pet / pet_std).min(), (pet / pet_std).max(), (pet / pet_std).mean()))
    print('  gma 30 年平均 %.1f mm/yr ; ERA5 FAO-56 ET0 平均 %.1f mm/yr'
          % (pet.sum() / 30, et0.sum() / 30))
    # 昼长因子检验：把 L 固定 12 vs 实际昼长
    for Lv, nm in ((12.0, 'L=12'),):
        p2 = 1.6 * (Lv / 12.0) * (N / 30.0) * (10.0 * Tm / I) ** a
        print('    %s: 比值 min %.4f max %.4f mean %.4f' % (nm, (pet / p2).min(), (pet / p2).max(), (pet / p2).mean()))
    # 试 I 的幂/系数
    for Iexp, co, nm in ((1.514, 6.75e-7, '标准'), (1.514, 0.0, 'a=0.76')):
        pass
    # 逐月比值
    ratio = pet / pet_std
    print('  逐月比值（1..12 月均值）: ', np.round([ratio[mons == m].mean() for m in range(1, 13)], 4))
    print()


if __name__ == '__main__':
    sec_dr()
    sec_ra()
    sec_hargreaves()
    sec_buishand()
    sec_snht()
    sec_pettitt()
    sec_mk()
    sec_index()
    sec_tw()
