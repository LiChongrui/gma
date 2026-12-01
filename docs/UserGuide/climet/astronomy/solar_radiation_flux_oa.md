---
title: solar_radiation_flux_oa
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.astronomy.solar_radiation_flux_oa</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">solar_radiation_flux_oa</span><span style="font-style: italic; color: black;font-size: 120%;">(day, lat):</span></span>

<p>Calculate extraatmospheric solar radiation flux (MJ/m2) based on the method recommended by FAO-56.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>day</b>: <code style="text-indent: 0em;">int||array</code>. </p>
<p style="margin-left: 4em;">Day of year. 1-365 (normal year) or 366 (leap year).</p>
<p style="margin-left: 2em;"><b>lat</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Latitude (°).</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
R_a &= \frac{24 \times 60}{\pi}\,G_s\,d_r\,
       \left(\omega_s \sin\varphi \sin\delta + \cos\varphi \cos\delta \sin\omega_s\right) \\
d_r &= 1 + 0.033\,\cos\!\left(\frac{2\pi J}{365}\right) \\
\omega_s &= \arccos\!\left(-\tan\varphi \tan\delta\right)
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>R<sub>a</sub></b>: extraterrestrial radiation
(MJ&middot;m<sup>-2</sup>&middot;day<sup>-1</sup>).</p>
<p style="margin-left: 2em;"><b>G<sub>s</sub></b>: solar constant
(0.0820 MJ&middot;m<sup>-2</sup>&middot;min<sup>-1</sup>).</p>
<p style="margin-left: 2em;"><b>d<sub>r</sub></b>: relative Earth&ndash;Sun distance.</p>
<p style="margin-left: 2em;"><b>&varphi;</b>: latitude (rad); <b>J</b>: day of the year;
<b>&delta;</b>: solar declination (rad); <b>&omega;<sub>s</sub></b>: sunset hour angle (rad).</p>
<p style="margin-left: 2em;">The relative distance is used in its original form (not the reciprocal
returned by <code style="text-indent: 0em;">earth_sun_relative_distance()</code>).</p>
<p style="margin-left: 2em;"><b>Reference</b>: FAO-56 (Allen et al., 1998), Eq. 21 and Eq. 25.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import climet
import numpy as np

lat = 43.8256
for day in (1, 172, 355):
    value = np.asarray(climet.astronomy.solar_radiation_flux_oa(day, lat)).ravel()[0]
    print('day %3d -> %.4f MJ m-2 day-1' % (day, value))

ra = np.asarray(climet.astronomy.solar_radiation_flux_oa(np.arange(1, 366), lat)).ravel()
print('annual mean %.4f MJ m-2 day-1' % ra.mean())
```

```text
day   1 -> 11.4703 MJ m-2 day-1
day 172 -> 41.9183 MJ m-2 day-1
day 355 -> 11.1588 MJ m-2 day-1
annual mean 26.8086 MJ m-2 day-1
```

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Allen, Richard et al (1998) Crop evapotranspiration - Guidelines for computing crop water requirements - FAO Irrigation and drainage paper 56 ISBN 92-5-104219-5</p>
