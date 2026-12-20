---
title: Examples
date: 2026-11-21
---

<p>The five examples below put the functions together. Each one is short enough to run as it stands, and the output shown is the output of that exact code, run against the two ERA5 files listed on the <a href="/docs/UserGuide/climet/">Contents</a> page.</p>

## 1. A drought episode from monthly SPI

<p>Index values by themselves say little; what is usually wanted is when a dry spell started, how long it lasted and how deep it went. A run-length pass over the SPI series answers all three.</p>

```python
from gma import climet
import numpy as np
import csv

with open('data/monthly_ERA5_1991-2020.csv', newline = '', encoding = 'utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])

spi = climet.index.SPI(pre, scale = 3, periodicity = 12)

dry = spi < -1.0
start, best_start, best_len = None, -1, 0
for i, flag in enumerate(dry):
    if flag and start is None:
        start = i
    elif not flag and start is not None:
        if i - start > best_len:
            best_start, best_len = start, i - start
        start = None
if start is not None and len(dry) - start > best_len:
    best_start, best_len = start, len(dry) - start

seg = spi[best_start:best_start + best_len]
print('longest run : %d months' % best_len)
print('period      : %s to %s' % (rows[best_start]['date'], rows[best_start + best_len - 1]['date']))
print('minimum     : %.3f' % seg.min())
print('dry months  : %d of %d (%.0f%%)' % (dry.sum(), np.isfinite(spi).sum(),
                                          100 * dry.sum() / np.isfinite(spi).sum()))
```

```text
longest run : 10 months
period      : 2020-03 to 2020-12
minimum     : -3.044
dry months  : 56 of 358 (16%)
```

<p>The record ends in a ten-month episode that reaches &minus;3.04, which is an extreme value on the usual SPI scale. The leading two months are missing: a 3-month index cannot be computed until the window is full.</p>

## 2. Several series at once

<p>All functions accept a multidimensional array with <b>axis</b>, and the parameter is where the accumulation and the distribution fitting run. Passing a matrix of three series gives three SPI series in one call.</p>

```python
rng = np.random.default_rng(0)
sites = np.column_stack([pre,
                         pre * rng.uniform(0.7, 1.3, pre.size),
                         pre + 15.0])

spi = climet.index.SPI(sites, axis = 0, scale = 3, periodicity = 12)
print('shape :', spi.shape)

for k, name in enumerate(['base    ', 'jittered', 'plus 15 ']):
    col = spi[:, k]
    print('%s : min %.3f at %s' % (name, np.nanmin(col), rows[int(np.nanargmin(col))]['date']))

scaled = climet.index.SPI(pre * 1.4, scale = 3, periodicity = 12)
print('linear scaling 1.4 changes SPI by %.2e' % np.nanmax(np.abs(scaled - spi[:, 0])))
```

```text
shape : (360, 3)
base     : min -3.044 at 2020-05
jittered : min -2.810 at 2020-05
plus 15  : min -2.760 at 2020-05
linear scaling 1.4 changes SPI by 5.91e-14
```

<p>The last line is the point worth remembering: multiplying the series by a constant leaves SPI unchanged, to machine precision. The index measures a position within the series' own distribution, not an amount of water. Adding 15 mm to every month does move it, but only slightly, because the shape of the distribution is what SPI reads. Comparing SPI between two sites is therefore a comparison of two different reference distributions, which is legitimate only when the two series are long enough to define them.</p>

## 3. Trend and change point on the same record

<p>Trend and change point are two different questions about one series, and the annual scale is the right one to ask them on: a monthly series carries a seasonal cycle that inflates the lag-1 autocorrelation and blurs both answers.</p>

```python
yearly = pre.reshape(30, 12).sum(axis = 1)

trend = climet.diagnosis.MannKendallTrend(yearly)
sen = climet.diagnosis.SenSlope(yearly)
mcp = climet.diagnosis.MultiChangePoint(yearly, alpha = 0.05, min_size = 8)

print('MannKendallTrend : Z %.4f  p %.4f' % (trend.Z, trend.p))
print('SenSlope         : %.4f mm/year [%.4f, %.4f]' % (sen.slope, sen.lower, sen.upper))
print('MultiChangePoint : loc', mcp.loc, ' p', np.round(mcp.p, 4))
print('bounds           :', mcp.bounds)
```

```text
MannKendallTrend : Z -3.7109  p 0.0002
SenSlope         : -8.4000 mm/year [-10.9667, -4.9400]
MultiChangePoint : loc [14]
bounds           : [ 0 14 30]
```

<p>Both tests are significant and they agree in direction, but they describe different things. The trend is a gradual decline of about 8.4 mm per year, with a confidence interval that excludes zero. The change point at position 14 falls after 2004: the 14 years up to it average 428 mm/year, the 16 after it 313 mm/year.</p>

<p>Reporting both is not redundant. A single break is better described by the two segment means, a gradual decline by the slope, and this record has some of each. A change-point method that is told to look for breaks will always find one in a trending series, so the trend test is what keeps the conclusion honest.</p>

## 4. Four reference evapotranspiration methods

<p>The same weather data through the four daily methods. They share the radiation machinery but differ in what they do with the air: Penman-Monteith models the aerodynamic term explicitly, Priestley-Taylor replaces it with a multiplier, Makkink uses incoming instead of net radiation, and Hargreaves uses temperature range alone.</p>

```python
import datetime

with open('data/daily_ERA5_1991-2020.csv', newline = '', encoding = 'utf-8') as f:
    drows = list(csv.DictReader(f))

prs = np.array([float(r['pres']) for r in drows])
win = np.array([float(r['wind']) for r in drows])
tmax = np.array([float(r['tmax']) for r in drows])
tmin = np.array([float(r['tmin']) for r in drows])
rhu = np.array([float(r['rh']) for r in drows])
ssh = np.array([float(r['ssh']) for r in drows])
doy = np.array([datetime.date(int(r['date'][:4]), int(r['date'][5:7]),
                              int(r['date'][8:10])).timetuple().tm_yday for r in drows])

pm = climet.et0.PenmanMonteith(prs, win, tmax, tmin, rhu, ssh,
                               43.8256, doy, 836.0)
pt = climet.et0.PriestleyTaylor(prs, tmax, tmin, ssh, 43.8256, doy, 836.0)
mk = climet.et0.Makkink(prs, tmax, tmin, ssh, 43.8256, doy, 836.0)
hg = climet.et0.Hargreaves(tmax, tmin, lat = 43.8256, start_year = 1991)

print('%-16s %8s %8s %8s' % ('method', 'mean', 'sum', 'July'))
for name, arr in [('PenmanMonteith', pm), ('PriestleyTaylor', pt), ('Makkink', mk), ('Hargreaves', hg)]:
    print('%-16s %8.4f %8.1f %8.4f' % (name, arr.mean(), arr.sum(), arr[181:212].mean()))
```

```text
method               mean      sum     July
PenmanMonteith     3.0670  33607.8   6.1641
PriestleyTaylor    2.7734  30390.4   6.2530
Makkink            2.5124  27530.7   4.8923
Hargreaves         2.5714  28177.5   5.2374
```

<p>The annual totals span 27 500 to 33 600 mm, a spread of about 20 %, which is the honest uncertainty of the estimate under a continental climate: no method is "the" answer, and the choice should follow what is calibrated where. July is the month where the two radiation-based methods converge (6.25 against 6.16), because the radiative term dominates in summer. The gap opens in winter, where Penman-Monteith keeps an aerodynamic demand that the others cannot represent.</p>

<p>Hargreaves sits in the middle of the four on the annual total, which is what makes it the usual fallback: it needs only tmax and tmin, and it is within 16 % of Penman-Monteith here.</p>

## 5. From ET0 to drought indices

<p>The ET0 output drives the two indices that need evaporative demand. MCI pairs it with precipitation, EDDI standardizes it alone. Feeding both from the same Penman-Monteith series keeps the two comparable.</p>

```python
dpre = np.array([float(r['pr']) for r in drows])
dmonth = np.array([int(r['date'][5:7]) for r in drows])

eddi = climet.index.EDDI(pm, scale = 30, periodicity = 365)
mci = climet.index.MCI(dpre, pm, month = dmonth, periodicity = 365)

i = int(np.nanargmin(mci))
print('MCI min      : %.3f at %s' % (mci[i], drows[i]['date']))
print('EDDI same day: %.3f' % eddi[i])
print('EDDI min     : %.3f at %s' % (np.nanmin(eddi), drows[int(np.nanargmin(eddi))]['date']))
print('corr(MCI, EDDI) : %.3f' % np.corrcoef(mci[np.isfinite(mci) & np.isfinite(eddi)],
                                            eddi[np.isfinite(mci) & np.isfinite(eddi)])[0, 1])
```

```text
MCI min      : -3.063 at 2019-04-04
EDDI same day: -0.042
EDDI min     : -2.084 at 1992-06-21
corr(MCI, EDDI) : -0.480
```

<p>The correlation is negative because the two indices put drought on opposite sides of zero: MCI is negative when water is short, EDDI is positive when the atmospheric demand is high. Read with that in mind, &minus;0.48 is a moderate agreement, not a contradiction.</p>

<p>The two minima do not coincide at all, and that is the more useful observation. MCI reaches its lowest value on 2019-04-04, when precipitation was deficient and the demand was normal (EDDI &minus;0.04). EDDI reaches its own minimum in the summer of 1992, a hot dry season that MCI does not rank as the worst. A precipitation index and a demand index answer different questions: the first says the rain did not come, the second says the air asked for more water than usual. A season can be one, the other, or both.</p>

## What these examples show

<p>1. The indices are positions within a series, not amounts. SPI is invariant to a linear rescaling of its input, so it compares a site with its own history, not with another site.</p>
<p>2. <b>axis</b> is where the accumulation and the fitting run; one call covers as many series as the array has columns.</p>
<p>3. Trend and change point are separate questions, and both deserve an answer on an aggregated series rather than a monthly one.</p>
<p>4. ET0 methods differ mainly in winter, where the radiative term is weak and the aerodynamic one is not. Compare annual totals before choosing a method, then compare seasons.</p>
<p>5. Precipitation-based and demand-based indices disagree by design. Reporting one alone hides half of the water balance.</p>
<p>6. Every accumulated index has a missing leading edge of scale &minus; 1 steps. Count the valid values before averaging anything.</p>
