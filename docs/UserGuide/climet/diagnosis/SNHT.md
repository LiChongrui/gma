---
title: SNHT
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.diagnosis.SNHT</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">SNHT</span><span style="font-style: italic; color: black;font-size: 120%;">(data, axis = <span style="color:#48566B">None</span>):</span></span>

<p style="font-size: 110%;color:#616AE5;">Example data: <a href="/data/monthly_ERA5_1991-2020.csv">monthly_ERA5_1991-2020.csv</a> (ERA5 reanalysis, monthly, 360 months; Urumqi 43.83&deg;N / 87.55&deg;E / 836 m, 1991&ndash;2020).</p>

<p>Checks homogeneity test using H. Alexandersson (1986) method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>data</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Data to be tested.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
\bar{x}_1 &= \frac{1}{k}\sum_{i=1}^{k} x_i, \qquad
\bar{x}_2 = \frac{1}{n-k}\sum_{i=k+1}^{n} x_i, \qquad
\sigma = \sqrt{\frac{\sum_{i=1}^{n}\left(x_i - \bar{x}\right)^{2}}{n-1}} \\
z_1 &= \frac{\bar{x}_1 - \bar{x}}{\sigma}, \qquad
      z_2 = \frac{\bar{x}_2 - \bar{x}}{\sigma} \\
T_k &= k z_1^{2} + (n-k) z_2^{2}, \qquad
      T = \max_{1 \le k \le n-1} T_k
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>&sigma;</b>: sample standard deviation of the series
(ddof = 1); <b>z<sub>1</sub></b> and <b>z<sub>2</sub></b>: the two segment means standardized by
&sigma; and by the overall mean.</p>
<p style="margin-left: 2em;"><b>T<sub>k</sub></b>: statistic of the split at k; <b>T</b>: its
maximum; <b>loc</b>: the split position (1-based index).</p>
<p style="margin-left: 2em;"><b>Reference</b>: Alexandersson (1986), WMO-No. 1015.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">namedtuple</code>. </p>
<p style="margin-left: 4em;">MAXT: Maximum of SNHT T Statistics.</p>
<p style="margin-left: 4em;">loc: Probable change point location index (Start from 1).</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import climet
import numpy as np
import csv

with open('data/monthly_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])

res = climet.diagnosis.SNHT(pre, axis=0)
print('MAXT = %.6f' % res.MAXT)
print('loc  = %d -> %s' % (res.loc, rows[res.loc - 1]['date']))
```

```text
MAXT = 17.685534
loc  = 166 -> 2004-10
```

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Alexandersson, H. 1986. A statistical homogeneity test for the precipitation series. Journal of Climatology 6(6): 661-667.</p>
<p style="text-indent: 2em;">WMO (2009) Manual on Homogeneity Assessment of Climate Data. WMO-No. 1015, World Meteorological Organization, Geneva.</p>
<p style="text-indent: 2em;">Hussain, M.M., Mahmud, I. & Bari, S.H. 2023. pyHomogeneity: A Python Package for Homogeneity Test of Time Series Data. Journal of Open Research Software 11(4): 427. DOI: 10.5334/jors.427</p>
