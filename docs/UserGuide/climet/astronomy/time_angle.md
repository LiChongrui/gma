---
title: time_angle
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.astronomy.time_angle</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">time_angle</span><span style="font-style: italic; color: black;font-size: 120%;">(day, lat):</span></span>

<p>Calculate hour angle based on the method recommended by FAO-56 (t).</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>day</b>: <code style="text-indent: 0em;">int||array</code>. </p>
<p style="margin-left: 4em;">Day of year. 1-365 (normal year) or 366 (leap year).</p>
<p style="margin-left: 2em;"><b>lat</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Latitude (°).</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\omega_s = \arccos\!\left(-\tan\varphi \tan\delta\right)
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>&omega;<sub>s</sub></b>: sunset hour angle (rad); it is negative
during the night and positive during the day.</p>
<p style="margin-left: 2em;"><b>&varphi;</b>: latitude (rad);
<b>&delta;</b>: solar declination (rad).</p>
<p style="margin-left: 2em;"><b>Reference</b>: FAO-56 (Allen et al., 1998), Eq. 25.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import climet
import numpy as np

lat = 43.8256
for day in (1, 172, 355):
    value = np.asarray(climet.astronomy.time_angle(day, lat)).ravel()[0]
    print('day %3d -> %.6f rad' % (day, value))
```

```text
day   1 -> 1.151686 rad
day 172 -> 1.999870 rad
day 355 -> 1.141742 rad
```

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Allen, Richard et al (1998) Crop evapotranspiration - Guidelines for computing crop water requirements - FAO Irrigation and drainage paper 56 ISBN 92-5-104219-5</p>
