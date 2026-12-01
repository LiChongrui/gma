---
title: CWDI
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.CWDI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">CWDI</span><span style="font-style: italic; color: black;font-size: 120%;">(pre, etc, axis = <span style="color:#48566B">None</span>, weights = <span style="color:#48566B">[0.1, 0.15, 0.2, 0.25, 0.3]</span>, duration_per_weight = <span style="color:#48566B">10</span>):</span></span>

<p style="font-size: 110%;color:#616AE5;">Example data: <a href="/data/daily_ERA5_1991-2020.csv">daily_ERA5_1991-2020.csv</a> (ERA5 reanalysis, daily, 10958 days; Urumqi 43.83&deg;N / 87.55&deg;E / 836 m, 1991&ndash;2020).</p>

<p>Calculate Crop Water Deficit Index.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>pre</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Precipitation (mm).</p>
<p style="margin-left: 2em;"><b>etc</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Crop water requirements (mm).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.</p>
<p style="margin-left: 2em;"><b>weights </b> = <code style="text-indent: 0em;">list</code>. <span style="color:#48566B;"> Default [0.1, 0.15, 0.2, 0.25, 0.3]</span>. </p>
<p style="margin-left: 4em;">Weighting factors. The length of weights determines the number of weighting factors, and the sum of weights should be 1. Date from oldest to newest.</p>
<p style="margin-left: 2em;"><b>duration_per_weight </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 10</span>. </p>
<p style="margin-left: 4em;">The length of water deficit corresponding to each weighting factor.</p>
<p style="margin-left: 2em;"><b>*Note</b>: <code style="text-indent: 0em;">The data used in calculating each CWDI is len(weights) × duration_per_weight</code>. </p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
D_j &= \max\!\left(1 - \frac{\displaystyle\sum_{t \in G_j} P_t}
                                  {\displaystyle\sum_{t \in G_j} ETC_t},\; 0\right) \times 100 \\[4pt]
CWDI &= \sum_{k=1}^{m} w_k\, D_k
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>G<sub>j</sub></b>: a block of
<code style="text-indent: 0em;">duration_per_weight</code> consecutive days;
<b>P<sub>t</sub></b>: precipitation of day t (mm);
<b>ETC<sub>t</sub></b>: crop water requirement of day t (mm).</p>
<p style="margin-left: 2em;"><b>D<sub>j</sub></b>: moisture deficit percentage of block j
(0&ndash;100); negative values are truncated to 0.</p>
<p style="margin-left: 2em;"><b>w<sub>k</sub></b>: weight of the k-th block (default
[0.1, 0.15, 0.2, 0.25, 0.3]); <b>m</b> = <code style="text-indent: 0em;">len(weights)</code>.</p>
<p style="margin-left: 2em;">The output is expressed in percent; the first
len(weights) &times; duration_per_weight &minus; 1 elements are NaN because the window is not
yet complete.</p>
<p style="margin-left: 2em;"><b>Reference</b>: Li Chongrui et al. (2019).</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array(%)</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import climet
import numpy as np
import csv

with open('data/daily_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])
etc = np.array([float(r['et0_fao']) for r in rows])

cwdi = np.asarray(climet.index.CWDI(pre, etc, axis=0)).ravel()
valid = ~np.isnan(cwdi)
print('shape :', cwdi.shape)
print('NaN at the head :', int((~valid).sum()))
print('first valid value : %.4f' % cwdi[valid][0])
print('mean %.4f  max %.4f' % (cwdi[valid].mean(), cwdi[valid].max()))
print('worst date : %s' % rows[int(np.nanargmax(cwdi))]['date'])
```

```text
shape : (10958,)
NaN at the head : 49
first valid value : 52.4546
mean 63.9873  max 97.7406
worst date : 1997-11-02
```

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Li Chongrui, You Songcai, Wu Yongfeng, Wang Yihao. 2019. Improved crop water deficit index for monitoring drought disaster change process of spring maize in the Northeast China. Transactions of the Chinese Society of Agricultural Engineering 35(21): 175-185. DOI: 10.11975/j.issn.1002-6819.2019.21.021</p>
