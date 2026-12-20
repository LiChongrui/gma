---
title: CIGreen
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.rsvi.CIGreen</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">CIGreen</span><span style="font-style: italic; color: black;font-size: 120%;">(green, red):</span></span>

<p>Calculate the Green Chlorophyll Index.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>green</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Green band reflectance.</p>
<p style="margin-left: 2em;"><b>red</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Red band reflectance.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\mathrm{CIGreen}=\frac{\rho_{\mathrm{green}}-\rho_{\mathrm{red}}}
{\rho_{\mathrm{green}}+\rho_{\mathrm{red}}}
$$


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>&rho;<sub>green</sub></b>: green band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>red</sub></b>: red band reflectance.</p>
<p style="margin-left: 2em;">Positions where the denominator is 0 are set to the nodata value (-9999).</p>


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.rsvi import index

green = [0.10, 0.14, 0.19, 0.24, 0.28]
red = [0.08, 0.12, 0.20, 0.30, 0.42]
ci_green = index.CIGreen(green, red)
print(ci_green.round(3))
```

```text
[ 0.111  0.077 -0.026 -0.111 -0.2  ]
```
