---
title: Pettitt
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.diagnosis.Pettitt</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">Pettitt</span><span style="font-style: italic; color: black;font-size: 120%;">(data, axis = <span style="color:#48566B">None</span>):</span></span>

<p style="font-size: 110%;color:#616AE5;">Example data: <a href="/data/monthly_ERA5_1991-2020.csv">monthly_ERA5_1991-2020.csv</a> (ERA5 reanalysis, monthly, 360 months; Urumqi 43.83&deg;N / 87.55&deg;E / 836 m, 1991&ndash;2020).</p>

<p>Checks homogeneity test using A. N. Pettitt's (1979) method.</p>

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
U_k^{*} &= 2\left|\sum_{i=1}^{k} R_i - \frac{k(n+1)}{2}\right| \\
U &= \max_{1 \le k \le n-1} U_k^{*}, \qquad
     k^{*} = \arg\max_{1 \le k \le n-1} U_k^{*} \\
p &= 2\,\exp\!\left(-\frac{6\,U^{2}}{n^{3} + n^{2}}\right)
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>R<sub>i</sub></b>: rank of the i-th observation;
<b>U<sub>k</sub><sup>*</sup></b>: Pettitt statistic for the split at k.</p>
<p style="margin-left: 2em;"><b>U</b>: the largest statistic of the series;
<b>k<sup>*</sup></b>: the change point (1-based index).</p>
<p style="margin-left: 2em;"><b>p</b>: significance probability of the change point.</p>
<p style="margin-left: 2em;"><b>Reference</b>: Pettitt (1979), WMO-No. 1015.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">namedtuple</code>. </p>
<p style="margin-left: 4em;">u_max: Maximum of absolute Pettitt's U Statistics.</p>
<p style="margin-left: 4em;">loc: Probable change point location index (Start from 1).</p>
<p style="margin-left: 4em;">p: p-value of the significance test.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import climet
import numpy as np
import csv

with open('data/monthly_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])

res = climet.diagnosis.Pettitt(pre, axis=0)
print('u_max = %.4f' % res.u_max)
print('loc   = %d -> %s' % (res.loc, rows[res.loc - 1]['date']))
print('p     = %.6f' % res.p)
```

```text
u_max = 7171.0000
loc   = 166 -> 2004-10
p     = 0.002735
```

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Pettitt, A.N. 1979. A non-parametric approach to change-point detection. Applied Statistics 28(2): 126-135.</p>
<p style="text-indent: 2em;">WMO (2009) Manual on Homogeneity Assessment of Climate Data. WMO-No. 1015, World Meteorological Organization, Geneva.</p>
<p style="text-indent: 2em;">Hussain, M.M., Mahmud, I. & Bari, S.H. 2023. pyHomogeneity: A Python Package for Homogeneity Test of Time Series Data. Journal of Open Research Software 11(4): 427. DOI: 10.5334/jors.427</p>
