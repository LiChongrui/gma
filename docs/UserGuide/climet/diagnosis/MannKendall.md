---
title: MannKendall
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.diagnosis.MannKendall</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">MannKendall</span><span style="font-style: italic; color: black;font-size: 120%;">(data, axis = <span style="color:#48566B">None</span>):</span></span>

<p style="font-size: 110%;color:#616AE5;">Example data: <a href="/data/monthly_ERA5_1991-2020.csv">monthly_ERA5_1991-2020.csv</a> (ERA5 reanalysis, monthly, 360 months; Urumqi 43.83&deg;N / 87.55&deg;E / 836 m, 1991&ndash;2020).</p>

<p>Mutation test for time series data based on Mann-Kendall method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>data</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">data to be tested.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
S_k &= \sum_{1 \le i < j \le k}\operatorname{sgn}\!\left(x_j - x_i\right) \\
E_k &= \frac{k(k-1)}{4}, \qquad
      \operatorname{Var}(S_k) = \frac{k(k-1)(2k+5)}{72} \\
UF_k &= \frac{S_k - E_k}{\sqrt{\operatorname{Var}(S_k)}} \\
UB_k &= -\frac{S_k^{\mathrm{rev}} - E_k^{\mathrm{rev}}}
             {\sqrt{\operatorname{Var}\!\left(S_k^{\mathrm{rev}}\right)}}
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>S<sub>k</sub></b>: cumulative sum of the pairwise sign comparisons
within the first k observations; <b>E<sub>k</sub></b> and <b>Var(S<sub>k</sub>)</b>: its expectation
and variance under the null hypothesis of no trend.</p>
<p style="margin-left: 2em;"><b>UF<sub>k</sub></b>: forward curve; the first element of the returned
array is 0 and the last one is the overall trend statistic.</p>
<p style="margin-left: 2em;"><b>UB<sub>k</sub></b>: backward curve, obtained from the same statistic
applied to the time-reversed series; the returned array is given in reverse time order, its last
element being 0.</p>
<p style="margin-left: 2em;">The intersection of the two curves indicates the change point.</p>
<p style="margin-left: 2em;"><b>Reference</b>: Mann (1945), Kendall (1975), WMO-No. 1015.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">namedtuple</code>. </p>
<p style="margin-left: 4em;">Contains both forward (UFk) and reverse (UBk) results.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import climet
import numpy as np
import csv

with open('data/monthly_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])

res = climet.diagnosis.MannKendall(pre, axis=0)
print('UFk[:6] :', np.asarray(res.UFk)[:6].round(4))
print('UBk[:6] :', np.asarray(res.UBk)[:6].round(4))
print('UFk at the last step : %.4f' % float(np.asarray(res.UFk)[-1]))
```

```text
UFk[:6] : [0.     1.     1.5667 1.3587 1.9596 2.4423]
UBk[:6] : [-3.6607 -3.7979 -3.9154 -3.9465 -4.0603 -4.0743]
UFk at the last step : -3.7378
```

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Mann, H.B. 1945. Nonparametric tests against trend. Journal of the American Statistical Association 40(202): 62-75.</p>
<p style="text-indent: 2em;">Kendall, M.G. 1975. Rank Correlation Methods. Griffin, London.</p>
<p style="text-indent: 2em;">WMO (2009) Manual on Homogeneity Assessment of Climate Data. WMO-No. 1015, World Meteorological Organization, Geneva.</p>
<p style="text-indent: 2em;">Hussain, M.M., Mahmud, I. & Bari, S.H. 2023. pyHomogeneity: A Python Package for Homogeneity Test of Time Series Data. Journal of Open Research Software 11(4): 427. DOI: 10.5334/jors.427</p>
