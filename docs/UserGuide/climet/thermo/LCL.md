---
title: LCL
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.thermo.LCL</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">LCL</span><span style="font-style: italic; color: black;font-size: 120%;">(tem, dpt, prs=None):</span></span>

<p>Calculate the lifting condensation level after Bolton (1980).</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>tem</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Air temperature (℃).</p>
<p style="margin-left: 2em;"><b>dpt</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Dew point temperature (℃). Broadcast against tem.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>prs</b>: <code style="text-indent: 0em;">float||array||None</code>. Default None. </p>
<p style="margin-left: 4em;">Air pressure of the starting level (hPa). None for the standard 1013.25 hPa.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
T_{LCL} = \frac{1}{\dfrac{1}{T_d - 56} + \dfrac{\ln(T / T_d)}{800}} + 56
$$

$$
P_{LCL} = P\left(\frac{T_{LCL}}{T}\right)^{1/0.2854}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>T</b> and <b>T<sub>d</sub></b> enter the first equation in kelvin; <b>P</b> is in hPa.</p>
<p style="margin-left: 2em;"><b>Returns two values</b>: the temperature (℃) and the pressure (hPa) of that level.</p>
<p style="margin-left: 2em;"><b>Height</b>: not returned. Convert P<sub>LCL</sub> with the hypsometric equation if a
height in meters is needed.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">tuple</code>. </p>
<p style="margin-left: 4em;">Temperature (℃) and pressure (hPa) of the lifting condensation level.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Bolton, David (1980) The Computation of Equivalent Potential Temperature. Monthly Weather Review 108(7): 1046-1053</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.climet import thermo

tl, pl = thermo.LCL(25.0, 16.7)
print(round(tl, 3), round(pl, 2))
```

```text
14.786 896.75
```
