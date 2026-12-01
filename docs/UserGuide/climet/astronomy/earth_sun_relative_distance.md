---
title: earth_sun_relative_distance
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.astronomy.earth_sun_relative_distance</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">earth_sun_relative_distance</span><span style="font-style: italic; color: black;font-size: 120%;">(Day):</span></span>

<p>Calculate sun earth relative distance (AU) based on the method recommended by FAO-56.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>Day</b>: <code style="text-indent: 0em;">int||array</code>. </p>
<p style="margin-left: 4em;">Day of year. 1-365 (normal year) or 366 (leap year).</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
d_r = \frac{1}{1 + 0.033\,\cos\!\left(\frac{2\pi J}{365}\right)}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>d<sub>r</sub></b>: inverse relative Earth&ndash;Sun distance
(dimensionless).</p>
<p style="margin-left: 2em;"><b>J</b>: day of the year (1&ndash;365; 366 in a leap year).</p>
<p style="margin-left: 2em;">The denominator is the FAO-56 Eq. 23 expression; the function returns
its <b>reciprocal</b>.</p>
<p style="margin-left: 2em;"><b>Reference</b>: FAO-56 (Allen et al., 1998), Eq. 23.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import climet
import numpy as np

for day in (1, 172, 355):
    value = np.asarray(climet.astronomy.earth_sun_relative_distance(day)).ravel()[0]
    print('day %3d -> %.6f' % (day, value))

days = np.arange(1, 366)
dr = np.asarray(climet.astronomy.earth_sun_relative_distance(days)).ravel()
print('min %.4f at day %d, max %.4f at day %d'
      % (dr.min(), days[np.argmin(dr)], dr.max(), days[np.argmax(dr)]))
```

```text
day   1 -> 0.968059
day 172 -> 1.033552
day 355 -> 0.968511
min 0.9681 at day 365, max 1.0341 at day 182
```

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Allen, Richard et al (1998) Crop evapotranspiration - Guidelines for computing crop water requirements - FAO Irrigation and drainage paper 56 ISBN 92-5-104219-5</p>
