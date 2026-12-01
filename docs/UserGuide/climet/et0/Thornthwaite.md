---
title: Thornthwaite
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.et0.Thornthwaite</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">Thornthwaite</span><span style="font-style: italic; color: black;font-size: 120%;">(tem, lat = <span style="color:#48566B">34.6</span>, axis = <span style="color:#48566B">None</span>, start_year = <span style="color:#48566B">1992</span>, start_month = <span style="color:#48566B">1</span>):</span></span>

<p style="font-size: 110%;color:#616AE5;">Example data: <a href="/data/monthly_ERA5_1991-2020.csv">monthly_ERA5_1991-2020.csv</a> (ERA5 reanalysis, monthly, 360 months; Urumqi 43.83&deg;N / 87.55&deg;E / 836 m, 1991&ndash;2020).</p>

<p>Calculate monthly potential evapotranspiration based on the Thornthwaite (1948) method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>tem</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Monthly mean temperature (℃).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>lat </b> = <code style="text-indent: 0em;">float||array</code>. <span style="color:#48566B;"> Default 34.6° N</span>. </p>
<p style="margin-left: 4em;">Data latitude value (°).</p>
<p style="margin-left: 4em;">*Note: If lat is an array, it should have the same shape as the input data on the non-computed axis!</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.</p>
<p style="margin-left: 2em;"><b>start_year </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 1992</span>. </p>
<p style="margin-left: 4em;">Data start year.</p>
<p style="margin-left: 2em;"><b>start_month </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Defaults 1</span>. </p>
<p style="margin-left: 4em;">Data start month of year.</p>
<p style="margin-left: 2em;"><b>*Note</b>: <code style="text-indent: 0em;">start_year||start_month are based on calculated axis!</code>. </p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
PET_m &= 16\,\left(\frac{L_m}{12}\right)\left(\frac{N_m}{30}\right)
            \left(\frac{10\,T_m}{I}\right)^{a} \\[4pt]
I &= \sum_{m=1}^{12}\left(\frac{T_m}{5}\right)^{1.514} \\[4pt]
a &= 6.75\times10^{-7}\,I^{3} - 7.71\times10^{-5}\,I^{2}
      + 1.792\times10^{-2}\,I + 0.49239
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>PET<sub>m</sub></b>: potential evapotranspiration of month m
(mm&middot;month<sup>-1</sup>).</p>
<p style="margin-left: 2em;"><b>T<sub>m</sub></b>: mean air temperature of month m (&deg;C);
monthly means at or below 0 &deg;C are set to 0.</p>
<p style="margin-left: 2em;"><b>I</b>: heat index, computed from the long-term mean monthly
temperature; <b>a</b>: the exponent derived from I.</p>
<p style="margin-left: 2em;"><b>L<sub>m</sub></b>: mean day length of month m (h);
<b>N<sub>m</sub></b>: number of days of month m (30 is the reference).</p>
<p style="margin-left: 2em;"><b>Reference</b>: Thornthwaite (1948) and its 1957 revision.</p>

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
tem = np.array([float(r['tmean']) for r in rows])

pet = np.asarray(climet.et0.Thornthwaite(tem, lat=43.8256, axis=0,
                                          start_year=1991, start_month=1)).ravel()
print('first 12 months (1991):', pet[:12].round(2))
print('annual total 1991 : %.1f mm' % pet[:12].sum())
print('mean annual PET  : %.1f mm' % pet.reshape(30, 12).sum(axis=1).mean())
```

```text
first 12 months (1991): [  0.     0.     0.    43.85  95.   129.39 150.31 121.07  83.09  33.4
   0.     0.  ]
annual total 1991 : 656.1 mm
mean annual PET  : 666.9 mm
```

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Thornthwaite, C.W. (1948) An approach toward a rational classification of climate. Geographical Review, Vol. 38, 55-94.</p>
<p style="text-indent: 2em;">Thornthwaite, C.W. 1948. An approach toward a rational classification of climate. Geographical Review 38: 55-94.</p>
<p style="text-indent: 2em;">Thornthwaite, C.W. & Mather, J.J. 1957. Problems in the climatological interpretation of moisture balance. In: The Theory and Practice of Water Resources Planning (WMO Bulletin No. 9), World Meteorological Organization, Geneva, pp. 57-63.</p>
