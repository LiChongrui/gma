---
title: PenmanMonteith
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.et0.PenmanMonteith</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">PenmanMonteith</span><span style="font-style: italic; color: black;font-size: 120%;">(prs, win, tmax, tmin, rhu, ssh, lat, Day, ele):</span></span>

<p style="font-size: 110%;color:#616AE5;">Example data: <a href="/data/daily_ERA5_1991-2020.csv">daily_ERA5_1991-2020.csv</a> (ERA5 reanalysis, daily, 10958 days; Urumqi 43.83&deg;N / 87.55&deg;E / 836 m, 1991&ndash;2020).</p>

<p>Calculate daily crop reference evapotranspiration based on the Penman-Monteith (FAO-56) method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>prs</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Daily mean air pressure (hPa).</p>
<p style="margin-left: 2em;"><b>win</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Average daily wind speed of 10m (m/s).</p>
<p style="margin-left: 2em;"><b>tmax</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Daily maximum temperature (℃).</p>
<p style="margin-left: 2em;"><b>tmin</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Daily minimum temperature (℃).</p>
<p style="margin-left: 2em;"><b>rhu</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Average daily relative humidity (%).</p>
<p style="margin-left: 2em;"><b>ssh</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Hours of sunshine (hr).</p>
<p style="margin-left: 2em;"><b>lat</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Latitude (°).</p>
<p style="margin-left: 2em;"><b>Day</b>: <code style="text-indent: 0em;">int||array</code>. </p>
<p style="margin-left: 4em;">Day of year. 1-365 (normal year) or 366 (leap year).</p>
<p style="margin-left: 2em;"><b>ele</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Altitude (m).</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
ET_0 &= \frac{\Delta\left(R_n - G\right) + \rho\,\dfrac{c_p}{V\,\gamma}\left(e_s - e_a\right)}
             {\Delta + \gamma\left(1 + \dfrac{c_p\,R_h}{V\,\gamma}\right)} \\[4pt]
e^{o}(T) &= 0.6108\,\exp\!\left(\frac{17.27\,T}{T + 237.3}\right), \qquad
e_s = \frac{e^{o}\!\left(T_{max}\right) + e^{o}\!\left(T_{min}\right)}{2} \\[4pt]
u_2 &= \frac{4.87\,u_{10}}{\ln\left(67.8\,z_w - 5.42\right)} \\[4pt]
R_{so} &= \left(0.75 + 2\,\frac{z}{100000}\right) R_a, \qquad
R_s = \left(a_s + b_s\,\frac{n_s}{N}\right) R_a \\[4pt]
R_n &= \left(1 - \alpha\right)R_s
      - \sigma\,\frac{\left(T_{max} + 273.15\right)^{4} + \left(T_{min} + 273.15\right)^{4}}{2}
        \left(0.34 - 0.14\sqrt{e_a}\right)\left(1.35\,\frac{R_s}{R_{so}} - 0.35\right) \\[4pt]
\gamma &= \frac{0.00163\,P \times 0.1}{2.45}, \qquad
\Delta = \frac{4098\,e^{o}\!\left(T_{mean}\right)}
                   {\left(T_{mean} + 237.3\right)^{2}}
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>ET<sub>0</sub></b>: reference crop evapotranspiration
(mm&middot;day<sup>-1</sup>); <b>&Delta;</b>: slope of the saturation vapour pressure curve
(kPa&middot;&deg;C<sup>-1</sup>); <b>&gamma;</b>: psychrometric constant
(kPa&middot;&deg;C<sup>-1</sup>).</p>
<p style="margin-left: 2em;"><b>R<sub>n</sub></b>: net radiation (MJ&middot;m<sup>-2</sup>&middot;
day<sup>-1</sup>); <b>G</b>: soil heat flux, taken as 0;
<b>R<sub>s</sub></b>: incoming short-wave radiation;
<b>R<sub>so</sub></b>: clear-sky short-wave radiation;
<b>u<sub>2</sub></b>: wind speed at 2 m (m&middot;s<sup>-1</sup>);
<b>n<sub>s</sub></b>: actual sunshine duration (h); <b>N</b>: day light hours (h).</p>
<p style="margin-left: 2em;"><b>e<sub>s</sub></b>: saturation vapour pressure;
<b>e<sub>a</sub></b>: actual vapour pressure; <b>P</b>: atmospheric pressure (hPa, converted to
kPa inside the expression); <b>z</b>: elevation (m);
<b>z<sub>w</sub></b>: height of the wind measurement (m).</p>
<p style="margin-left: 2em;">The constants are a<sub>s</sub> = 0.25, b<sub>s</sub> = 0.50,
&alpha; = 0.23, &rho; = 1.204 kg&middot;m<sup>-3</sup>, c<sub>p</sub> = 1.013 J&middot;kg<sup>-1</sup>&middot;
K<sup>-1</sup> and &sigma; = 4.903&times;10<sup>-9</sup> MJ&middot;K<sup>-4</sup>&middot;m<sup>-2</sup>&middot;
day<sup>-1</sup>.</p>
<p style="margin-left: 2em;"><b>Reference</b>: Penman (1948), Monteith (1965), FAO-56 Eq. 6&ndash;14.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">float||array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import climet
import numpy as np
import csv
import datetime

with open('data/daily_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
prs = np.array([float(r['pres']) for r in rows])
win = np.array([float(r['wind']) for r in rows])
tmax = np.array([float(r['tmax']) for r in rows])
tmin = np.array([float(r['tmin']) for r in rows])
rhu = np.array([float(r['rh']) for r in rows])
ssh = np.array([float(r['ssh']) for r in rows])

doy = np.array([datetime.date(int(r['date'][:4]), int(r['date'][5:7]),
                              int(r['date'][8:10])).timetuple().tm_yday for r in rows])

et0 = np.asarray(climet.et0.PenmanMonteith(prs, win, tmax, tmin, rhu, ssh,
                                           43.8256, doy, 836.0)).ravel()
print('shape       :', et0.shape)
print('first 5 days:', et0[:5].round(4))
print('annual mean : %.4f mm/day' % et0.mean())
print('annual sum  : %.1f mm' % et0.sum())
```

```text
shape       : (10958,)
first 5 days: [0.3579 0.3429 0.3162 0.3451 0.364 ]
annual mean : 3.0670 mm/day
annual sum  : 33607.8 mm
```

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Penman, H.L. 1948. The evaporation of water from soil and plant surfaces. Journal of the Royal Meteorological Society 74: 97-122.</p>
<p style="text-indent: 2em;">Monteith, J.L. 1965. Evaporation from soil and plant surfaces. Journal of Applied Meteorology 4: 245-254.</p>
<p style="text-indent: 2em;">Allen, Richard et al (1998) Crop evapotranspiration - Guidelines for computing crop water requirements - FAO Irrigation and drainage paper 56 ISBN 92-5-104219-5</p>
