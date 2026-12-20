---
title: GI
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.rsvi.GI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">GI</span><span style="font-style: italic; color: black;font-size: 120%;">(green, red):</span></span>

<p>Calculate the Greenness Index.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>green</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Green band reflectance.</p>
<p style="margin-left: 2em;"><b>red</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Red band reflectance.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\mathrm{GI}=\frac{\rho_{\mathrm{green}}}{\rho_{\mathrm{red}}}
$$


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>&rho;<sub>green</sub></b>: green band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>red</sub></b>: red band reflectance.</p>
<p style="margin-left: 2em;">Values above 1 mean the green band is brighter than the red one, which is the usual sign of vegetation. Positions where the red band is 0 are set to -9999.</p>


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.rsvi import index

green = [0.10, 0.14, 0.19, 0.24, 0.28]
red = [0.08, 0.12, 0.20, 0.30, 0.42]
gi = index.GI(green, red)
print(gi.round(2))
```

```text
[1.25 1.17 0.95 0.8  0.67]
```
