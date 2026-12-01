---
title: declination
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.astronomy.declination</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">declination</span><span style="font-style: italic; color: black;font-size: 120%;">(day):</span></span>

<p>Calculate declination (red) based on the method recommended by FAO-56.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>day</b>: <code style="text-indent: 0em;">int||array</code>. </p>
<p style="margin-left: 4em;">Day of year. 1-365 (normal year) or 366 (leap year).</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\delta = 0.409\,\sin\!\left(\frac{2\pi J}{365} - 1.39\right)
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>J</b>: day of the year (1&ndash;365; 366 in a leap year).</p>
<p style="margin-left: 2em;"><b>&delta;</b>: solar declination (rad); positive when the sub-solar
point lies in the northern hemisphere.</p>
<p style="margin-left: 2em;"><b>Reference</b>: FAO-56 (Allen et al., 1998), Eq. 24.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import climet
import numpy as np

for day in (1, 172, 355):
    value = np.asarray(climet.astronomy.declination(day)).ravel()[0]
    print('day %3d -> %.6f rad' % (day, value))
```

```text
day   1 -> -0.401008 rad
day 172 -> 0.409000 rad
day 355 -> -0.408985 rad
```

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Allen, Richard et al (1998) Crop evapotranspiration - Guidelines for computing crop water requirements - FAO Irrigation and drainage paper 56 ISBN 92-5-104219-5</p>
