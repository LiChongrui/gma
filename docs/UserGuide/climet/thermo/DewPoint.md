---
title: DewPoint
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.thermo.DewPoint</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">DewPoint</span><span style="font-style: italic; color: black;font-size: 120%;">(tem, rhu):</span></span>

<p>Calculate the dew point temperature by inverting the Tetens equation.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>tem</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Air temperature (℃).</p>
<p style="margin-left: 2em;"><b>rhu</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Relative humidity (%). Broadcast against tem.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
T_d = \frac{237.3\,\ln\!\left(e_a / 0.6108\right)}{17.27 - \ln\!\left(e_a / 0.6108\right)}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>e<sub>a</sub></b>: actual vapor pressure (kPa), see VaporPressure.</p>
<p style="margin-left: 2em;"><b>T<sub>d</sub></b>: dew point temperature (℃).</p>
<p style="margin-left: 2em;"><b>Edge case</b>: rhu of 0 makes e<sub>a</sub> vanish, the logarithm diverges and
the result is nan.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Dew point temperature (℃).</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Allen, Richard et al (1998) Crop evapotranspiration - Guidelines for computing crop water requirements - FAO Irrigation and drainage paper 56 ISBN 92-5-104219-5</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.climet import thermo

print(round(thermo.DewPoint(25.0, 60.0), 3))
```

```text
16.696
```
