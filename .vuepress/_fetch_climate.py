# -*- coding: utf-8 -*-
"""下载 ERA5 真实逐日气象序列（Open-Meteo Archive API），并生成月尺度 CSV。

站点：乌鲁木齐 43.8256N, 87.6168E（高程 862 m）
时段：1991-01-01 ~ 2020-12-31（30 年，满足 SPI/SPEI 的最小样本要求）

产出（写入 D:\\github\\gma\\.vuepress\\public\\data）：
  daily_ERA5_1991-2020.csv    逐日：降水/最高温/最低温/均温/风速/相对湿度/气压/日照/辐射/FAO56 ET0
  monthly_ERA5_1991-2020.csv  月尺度：上述要素的月聚合 + 月降水距平百分比
"""
import json
import os
import urllib.request
from datetime import datetime

API = ("https://archive-api.open-meteo.com/v1/archive"
       "?latitude=43.8256&longitude=87.6168"
       "&start_date=1991-01-01&end_date=2020-12-31"
       "&daily=precipitation_sum,temperature_2m_max,temperature_2m_min,temperature_2m_mean,"
       "wind_speed_10m_mean,relative_humidity_2m_mean,surface_pressure_mean,"
       "sunshine_duration,shortwave_radiation_sum,et0_fao_evapotranspiration"
       "&timezone=Asia%2FShanghai")

OUT = r'D:\github\gma\.vuepress\public\data'
os.makedirs(OUT, exist_ok=True)

print('downloading ...')
with urllib.request.urlopen(API, timeout=180) as resp:
    js = json.load(resp)

daily = js['daily']
dates = daily['time']
n = len(dates)
print('days:', n, 'elev:', js.get('elevation'))

# 单位换算：风速 km/h -> m/s；日照 s -> h
wind = [None if v is None else v / 3.6 for v in daily['wind_speed_10m_mean']]
ssh = [None if v is None else v / 3600.0 for v in daily['sunshine_duration']]

cols = ['date', 'pr', 'tmax', 'tmin', 'tmean', 'wind', 'rh', 'pres', 'ssh', 'srad', 'et0_fao']
rows = []
for i in range(n):
    rows.append([
        dates[i],
        daily['precipitation_sum'][i],
        daily['temperature_2m_max'][i],
        daily['temperature_2m_min'][i],
        daily['temperature_2m_mean'][i],
        wind[i],
        daily['relative_humidity_2m_mean'][i],
        daily['surface_pressure_mean'][i],
        ssh[i],
        daily['shortwave_radiation_sum'][i],
        daily['et0_fao_evapotranspiration'][i],
    ])

daily_csv = os.path.join(OUT, 'daily_ERA5_1991-2020.csv')
with open(daily_csv, 'w', encoding='utf-8', newline='') as f:
    f.write(','.join(cols) + '\n')
    for r in rows:
        f.write(','.join('' if v is None else (f'{v:.3f}' if isinstance(v, float) else str(v))
                        for v in r) + '\n')
print('written:', daily_csv, os.path.getsize(daily_csv) // 1024, 'KB')

# ---------------- 月尺度聚合 ----------------
import statistics as st

months = {}
for r in rows:
    y, m = int(r[0][:4]), int(r[0][5:7])
    months.setdefault((y, m), []).append(r)

def agg(vals, how='sum'):
    vals = [v for v in vals if v is not None]
    if not vals:
        return None
    if how == 'sum':
        return round(sum(vals), 3)
    if how == 'mean':
        return round(sum(vals) / len(vals), 3)
    if how == 'max':
        return round(max(vals), 3)
    if how == 'min':
        return round(min(vals), 3)
    return None

mrows = []
for (y, m) in sorted(months):
    rec = months[(y, m)]
    mrows.append([
        f'{y}-{m:02d}',
        agg([r[1] for r in rec], 'sum'),      # pr
        agg([r[2] for r in rec], 'mean'),     # tmax
        agg([r[3] for r in rec], 'mean'),     # tmin
        agg([r[4] for r in rec], 'mean'),     # tmean
        agg([r[5] for r in rec], 'mean'),     # wind
        agg([r[6] for r in rec], 'mean'),     # rh
        agg([r[7] for r in rec], 'mean'),     # pres
        agg([r[8] for r in rec], 'sum'),      # ssh
        agg([r[9] for r in rec], 'sum'),      # srad
        agg([r[10] for r in rec], 'sum'),     # et0_fao
        len(rec),
    ])

# 各月多年平均降水（用于 PAP/PCI 的多年平均基准）
month_mean = {}
for i in range(12):
    vals = [mrows[j][1] for j in range(len(mrows)) if j % 12 == i]
    month_mean[i] = sum(vals) / len(vals)

for j, r in enumerate(mrows):
    r.append(round(r[1] / month_mean[j % 12] * 100, 3))   # 降水距平百分比 %

mcols = ['date', 'pr', 'tmax', 'tmin', 'tmean', 'wind', 'rh', 'pres', 'ssh', 'srad', 'et0_fao', 'days', 'pre_pct']
monthly_csv = os.path.join(OUT, 'monthly_ERA5_1991-2020.csv')
with open(monthly_csv, 'w', encoding='utf-8', newline='') as f:
    f.write(','.join(mcols) + '\n')
    for r in mrows:
        f.write(','.join('' if v is None else str(v) for v in r) + '\n')
print('written:', monthly_csv, os.path.getsize(monthly_csv) // 1024, 'KB')
print('monthly mean pr per calendar month:',
      [round(month_mean[i], 2) for i in range(12)])
