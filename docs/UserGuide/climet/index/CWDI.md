---
title: CWDI
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.CWDI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">CWDI</span><span style="font-style: italic; color: black;font-size: 120%;">(pre, etc, axis = <span style="color:#48566B">None</span>, weights = <span style="color:#48566B">None</span>, duration_per_weight = <span style="color:#48566B">10</span>):</span></span>

<p>Calculates the Crop Water Deficit Index.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>pre</b>: <code style="text-indent: 0em;">array</code>.</p>
<p style="margin-left: 4em;">Precipitation (mm).</p>
<p style="margin-left: 2em;"><b>etc</b>: <code style="text-indent: 0em;">array</code>.</p>
<p style="margin-left: 4em;">Crop water requirements (mm).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default None</span>.</p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data is expanded to 1 dimension for calculation.</p>
<p style="margin-left: 2em;"><b>weights</b> = <code style="text-indent: 0em;">list or None</code>. <span style="color:#48566B"> Default None</span>.</p>
<p style="margin-left: 4em;">Weighting factors, from the oldest period to the newest. Their length sets how many periods are weighted and the sum should be 1. Default(None) is [0.1, 0.15, 0.2, 0.25, 0.3].</p>
<p style="margin-left: 2em;"><b>duration_per_weight</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default 10</span>.</p>
<p style="margin-left: 4em;">Length of the water deficit behind each weighting factor.</p>
<p style="margin-left: 2em;">The series behind one CWDI value is len(weights) * duration_per_weight long.</p>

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
<p style="margin-left: 2em;"><code style="text-indent: 0em;">array</code></p>
<p style="margin-left: 4em;">The result, in percent.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">Li C R, You S C, Wu Y F, et al. Improved crop water deficit index for monitoring drought disaster change process of spring maize in the Northeast China[J]. Transactions of the CSAE, 2019, 35(21): 175-185.</p>

## Example

```python
from gma import sample_data
from gma.climet import index

d = sample_data.get('daily')
pre = d.data['pr']
pet = d.data['et0_fao']
cwdi = index.CWDI(pre, pet)
print(cwdi.round(1)[60:66])
print('mean %.1f %%' % cwdi[49:].mean())
```

```text
[68.6 68.8 69.9 70.1 73.4 78.6]
mean 72.0 %
```
