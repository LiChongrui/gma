---
title: PAP
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.PAP</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">PAP</span><span style="font-style: italic; color: black;font-size: 120%;">(pre, axis = <span style="color:#48566B">None</span>, scale = <span style="color:#48566B">1</span>, periodicity = <span style="color:#48566B">12</span>):</span></span>

<p style="font-size: 110%;color:#616AE5;">Example data: <a href="/data/monthly_ERA5_1991-2020.csv">monthly_ERA5_1991-2020.csv</a> (ERA5 reanalysis, monthly, 360 months; Urumqi 43.83&deg;N / 87.55&deg;E / 836 m, 1991&ndash;2020).</p>

<p>Calculate fluctuation of precipitation to multi-year averages.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>pre</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Precipitation (mm).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.</p>
<p style="margin-left: 2em;"><b>scale </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 1</span>. </p>
<p style="margin-left: 4em;">Time scale. For example: 1, 3 or others.</p>
<p style="margin-left: 2em;"><b>periodicity </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 12</span>. </p>
<p style="margin-left: 4em;">Periodicity of data. For example: the monthly scale can have a period of 12.</p>
<p style="margin-left: 2em;"><b>*Note</b>: <code style="text-indent: 0em;">scale||periodicity are based on calculated axis!</code>. </p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
PAP_i = \frac{P_i - \bar{P}_i}{\bar{P}_i}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>P<sub>i</sub></b>: precipitation of the period (mm);
<b>P&#772;<sub>i</sub></b>: long-term mean precipitation of the same calendar period (mm).</p>
<p style="margin-left: 2em;">The result is a <b>ratio</b>: 0 means the period is at its long-term
mean, positive values are wetter and negative values drier. Multiply by 100 to obtain a
percentage.</p>
<p style="margin-left: 2em;"><b>Reference</b>: GB/T 20481-2017, Appendix A.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import climet
import numpy as np
import csv

with open('data/monthly_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])

pap = np.asarray(climet.index.PAP(pre, axis=0)).ravel()
print('shape :', pap.shape)
print('first 12 months:', pap[:12].round(4))
print('min %.4f at %s' % (pap.min(), rows[int(np.argmin(pap))]['date']))
print('max %.4f at %s' % (pap.max(), rows[int(np.argmax(pap))]['date']))
```

```text
shape : (360,)
first 12 months: [-0.0179 -0.0904 -0.012  -0.7551 -0.4956  0.3051 -0.1297  0.0268 -0.2209
 -0.3211 -0.5438  0.1892]
min -0.9751 at 2019-03
max 2.1526 at 1999-08
```

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">GB/T 20481-2017 气象干旱等级 Grades of meteorological drought. 国家质量监督检验检疫总局、中国国家标准化管理委员会发布, 2017-09-07 发布, 2018-04-01 实施.</p>
