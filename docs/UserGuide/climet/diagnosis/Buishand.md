---
title: Buishand
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.diagnosis.Buishand</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">Buishand</span><span style="font-style: italic; color: black;font-size: 120%;">(data, axis = <span style="color:#48566B">None</span>, method = <span style="color:#48566B">"Q"</span>):</span></span>

<p style="font-size: 110%;color:#616AE5;">Example data: <a href="/data/monthly_ERA5_1991-2020.csv">monthly_ERA5_1991-2020.csv</a> (ERA5 reanalysis, monthly, 360 months; Urumqi 43.83&deg;N / 87.55&deg;E / 836 m, 1991&ndash;2020).</p>

<p>Checks homogeneity test using Buishand's methods proposed in T. A. Buishand (1982).</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>data</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Data to be tested.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.</p>
<p style="margin-left: 2em;"><b>method </b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'Q'</span>. </p>
<p style="margin-left: 4em;">Buishand's method. Supported methods include:</p>
<p style="margin-left: 4em;">'Q', 'Range', 'LL Ration', 'U'.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
\bar{x} &= \frac{1}{n}\sum_{i=1}^{n} x_i, \qquad
\sigma = \sqrt{\frac{1}{n}\sum_{i=1}^{n}\left(x_i - \bar{x}\right)^{2}}, \qquad
S_k = \frac{1}{\sigma}\sum_{i=1}^{k}\left(x_i - \bar{x}\right) \\
Q &= \frac{\max_{1 \le k \le n}\left|S_k\right|}{\sqrt{n}} \\
R &= \frac{\max_{1 \le k \le n} S_k - \min_{1 \le k \le n} S_k}{\sqrt{n}} \\
V &= \frac{\max_{1 \le k \le n-1}\left|S_k\right|}{\sqrt{k(n-k)}} \\
U &= \frac{1}{n(n+1)}\sum_{k=1}^{n-1} S_k^{2}
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>&sigma;</b>: population standard deviation of the series
(ddof = 0); <b>S<sub>k</sub></b>: cumulative deviation of the first k observations, scaled by
&sigma;.</p>
<p style="margin-left: 2em;"><b>Q</b>, <b>R</b>, <b>V</b>, <b>U</b>: the four statistics of the test,
selected with <code style="text-indent: 0em;">method</code> = 'Q', 'Range', 'LL Ration' or 'U'.</p>
<p style="margin-left: 2em;"><b>loc</b>: index of the largest |S<sub>k</sub>| (1-based), reported for
every method.</p>
<p style="margin-left: 2em;"><b>Reference</b>: Buishand (1982), WMO-No. 1015.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">namedtuple</code>. </p>
<p style="margin-left: 4em;">Statistic:</p>
<p style="margin-left: 6em;">R('Range'): Buishand's Q Statistics range divided by squire root of sample size [R/sqrt(n)].</p>
<p style="margin-left: 6em;">Q('Q'): Maximum of absolute Buishand's Q Statistics divided by squire root of sample size [Q/sqrt(n)].</p>
<p style="margin-left: 6em;">V('LL Ration'): Maximum of absolute Buishand's weighted adjusted partial sum S.</p>
<p style="margin-left: 6em;">U('U'): Buishand's U Statistics.</p>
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

for method in ('Q', 'Range', 'LL Ration', 'U'):
    res = climet.diagnosis.Buishand(pre, axis=0, method=method)
    name, value = res._fields[0], getattr(res, res._fields[0])
    print('%-10s -> %-2s = %.6f, loc = %d' % (method, name, value, res.loc))
```

```text
Q          -> Q  = 2.099257, loc = 166
Range      -> R  = 2.424569, loc = 166
LL Ration  -> R  = 0.221953, loc = 166
U          -> U  = 1.811573, loc = 166
```

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Buishand, T.A. 1982. The use of partial sums in testing change points. Hydrological Journal 13(3): 231-243.</p>
<p style="text-indent: 2em;">WMO (2009) Manual on Homogeneity Assessment of Climate Data. WMO-No. 1015, World Meteorological Organization, Geneva.</p>
<p style="text-indent: 2em;">Hussain, M.M., Mahmud, I. & Bari, S.H. 2023. pyHomogeneity: A Python Package for Homogeneity Test of Time Series Data. Journal of Open Research Software 11(4): 427. DOI: 10.5334/jors.427</p>
