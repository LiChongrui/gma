---
title: RMI
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.RMI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">RMI</span><span style="font-style: italic; color: black;font-size: 120%;">(pre, pet, axis = <span style="color:#48566B">None</span>, scale = <span style="color:#48566B">1</span>):</span></span>

<p style="font-size: 110%;color:#616AE5;">Example data: <a href="/data/monthly_ERA5_1991-2020.csv">monthly_ERA5_1991-2020.csv</a> (ERA5 reanalysis, monthly, 360 months; Urumqi 43.83&deg;N / 87.55&deg;E / 836 m, 1991&ndash;2020).</p>

<p>Calculate Relative Moisture Index.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>pre</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Precipitation (mm).</p>
<p style="margin-left: 2em;"><b>pet</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Potential evapotranspiration (mm).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.</p>
<p style="margin-left: 2em;"><b>scale </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 1</span>. </p>
<p style="margin-left: 4em;">Time scale. For example: 1, 3 or others.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
RMI_i = \frac{P_i}{ET_{0,i}}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>P<sub>i</sub></b>: precipitation of the period (mm);
<b>ET<sub>0,i</sub></b>: reference crop evapotranspiration of the same period (mm).</p>
<p style="margin-left: 2em;">The result is a <b>ratio</b>: 1 means that precipitation and
evapotranspiration are balanced, values above 1 indicate a water surplus and values below 1 a
water deficit.</p>
<p style="margin-left: 2em;"><b>Reference</b>: GB/T 20481-2017, Appendix B.</p>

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
etc = np.array([float(r['et0_fao']) for r in rows])

rmi = np.asarray(climet.index.RMI(pre, etc, axis=0)).ravel()
print('shape :', rmi.shape)
print('first 12 months:', rmi[:12].round(4))
print('min %.4f at %s' % (rmi.min(), rows[int(np.argmin(rmi))]['date']))
print('max %.4f at %s' % (rmi.max(), rows[int(np.argmax(rmi))]['date']))
```

```text
shape : (360,)
first 12 months: [-0.6459 -0.6006 -0.5808 -0.9065 -0.8483 -0.6917 -0.7924 -0.7272 -0.7958
 -0.7032 -0.7254 -0.286 ]
min -0.9904 at 2019-03
max 0.4869 at 2016-10
```

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">GB/T 20481-2017 气象干旱等级 Grades of meteorological drought. 国家质量监督检验检疫总局、中国国家标准化管理委员会发布, 2017-09-07 发布, 2018-04-01 实施.</p>
