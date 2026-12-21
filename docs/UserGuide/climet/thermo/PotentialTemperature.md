---
title: PotentialTemperature
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.thermo.PotentialTemperature</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">PotentialTemperature</span><span style="font-style: italic; color: black;font-size: 120%;">(tem, prs):</span></span>

<p>Calculate the potential temperature by the Poisson equation.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>tem</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Air temperature (℃).</p>
<p style="margin-left: 2em;"><b>prs</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Air pressure (hPa). Broadcast against tem.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\theta = (T + 273.15)\left(\frac{1000}{P}\right)^{R / c_p}, \qquad R / c_p = 0.2854
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>T</b>: air temperature (℃); <b>P</b>: air pressure (hPa).</p>
<p style="margin-left: 2em;"><b>&theta;</b>: potential temperature (K), referred to 1000 hPa.</p>
<p style="margin-left: 2em;"><b>R/c<sub>p</sub></b>: ratio of the gas constant to the specific heat of dry air.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">float||array</code>. </p>
<p style="margin-left: 4em;">Potential temperature (K).</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Wallace, John and Hobbs, Peter (2006) Atmospheric Science: An Introductory Survey, 2nd edition ISBN 978-0-12-732951-2</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.climet import thermo

print(round(thermo.PotentialTemperature(25.0, 850.0), 3))
```

```text
312.305
```
