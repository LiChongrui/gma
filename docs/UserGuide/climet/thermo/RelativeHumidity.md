---
title: RelativeHumidity
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.thermo.RelativeHumidity</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">RelativeHumidity</span><span style="font-style: italic; color: black;font-size: 120%;">(tem, dpt):</span></span>

<p>Calculate the relative humidity from the air temperature and the dew point.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>tem</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Air temperature (℃).</p>
<p style="margin-left: 2em;"><b>dpt</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Dew point temperature (℃). Broadcast against tem.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
RH = 100\,\frac{e^{\circ}(T_d)}{e^{\circ}(T)}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>T</b>: air temperature (℃); <b>T<sub>d</sub></b>: dew point temperature (℃).</p>
<p style="margin-left: 2em;"><b>e&deg;</b>: saturation vapor pressure (kPa), see SaturationVaporPressure.</p>
<p style="margin-left: 2em;"><b>Consistency</b>: the inverse of DewPoint on the same equation, so
RelativeHumidity(tem, DewPoint(tem, rhu)) returns rhu to machine precision.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Relative humidity (%).</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Allen, Richard et al (1998) Crop evapotranspiration - Guidelines for computing crop water requirements - FAO Irrigation and drainage paper 56 ISBN 92-5-104219-5</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.climet import thermo

print(round(thermo.RelativeHumidity(15.0, 8.0), 3))
```

```text
62.906
```
