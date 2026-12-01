---
title: day_light_hours
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.astronomy.day_light_hours</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">day_light_hours</span><span style="font-style: italic; color: black;font-size: 120%;">(day, lat):</span></span>

<p>Calculate daylight hours (h) based on the method recommended by FAO-56.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>day</b>: <code style="text-indent: 0em;">int||array</code>. </p>
<p style="margin-left: 4em;">Day of year. 1-365 (normal year) or 366 (leap year).</p>
<p style="margin-left: 2em;"><b>lat</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Latitude (°).</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
N = \frac{24}{\pi}\,\omega_s
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>N</b>: day light hours (h).</p>
<p style="margin-left: 2em;"><b>&omega;<sub>s</sub></b>: sunset hour angle (rad), computed
internally from the latitude and the day of the year.</p>
<p style="margin-left: 2em;"><b>Reference</b>: FAO-56 (Allen et al., 1998), Eq. 34.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import climet
import numpy as np

lat = 43.8256
for day in (1, 172, 355):
    value = np.asarray(climet.astronomy.day_light_hours(day, lat)).ravel()[0]
    print('day %3d -> %.4f h' % (day, value))

dl = np.asarray(climet.astronomy.day_light_hours(np.arange(1, 366), lat)).ravel()
print('annual mean %.4f h' % dl.mean())
```

```text
day   1 -> 8.7982 h
day 172 -> 15.2779 h
day 355 -> 8.7223 h
annual mean 12.0000 h
```

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Allen, Richard et al (1998) Crop evapotranspiration - Guidelines for computing crop water requirements - FAO Irrigation and drainage paper 56 ISBN 92-5-104219-5</p>
