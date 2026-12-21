---
title: WetBulbTemperature
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.thermo.WetBulbTemperature</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">WetBulbTemperature</span><span style="font-style: italic; color: black;font-size: 120%;">(tem, rhu, prs=None):</span></span>

<p>Calculate the wet bulb temperature by solving the psychrometric equation.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>tem</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Air temperature (℃).</p>
<p style="margin-left: 2em;"><b>rhu</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Relative humidity (%). Broadcast against tem.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>prs</b>: <code style="text-indent: 0em;">float||array||None</code>. Default None. </p>
<p style="margin-left: 4em;">Air pressure (hPa). None for the standard 1013.25 hPa.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
e^{\circ}(T_w) - e_a = \gamma\,(T - T_w), \qquad \gamma = 0.00066\,P\,(1 + 0.00115\,T_w)
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>P</b>: air pressure (hPa); <b>e<sub>a</sub></b>: actual vapor pressure (hPa).</p>
<p style="margin-left: 2em;"><b>&gamma;</b>: psychrometric constant (hPa/℃), which varies slowly with T<sub>w</sub>.</p>
<p style="margin-left: 2em;"><b>Solver</b>: the approximation of Stull (2011) seeds a Newton iteration and six
steps are enough, because the seed itself is within about 1 ℃. The returned value is therefore
the psychrometric solution, not the fit. Outside &minus;20~50 ℃ the seed loses accuracy and the
iteration may need more steps.</p>
<p style="margin-left: 2em;"><b>Bound</b>: the result never exceeds the air temperature and never falls below
the dew point.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Wet bulb temperature (℃).</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Stull, Roland (2011) Wet-Bulb Temperature from Relative Humidity and Air Temperature. Journal of Applied Meteorology and Climatology 50(11): 2267-2269</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.climet import thermo

print(round(thermo.WetBulbTemperature(25.0, 60.0), 3))
```

```text
19.547
```
