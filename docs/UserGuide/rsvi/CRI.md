---
title: CRI
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.rsvi.CRI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">CRI</span><span style="font-style: italic; color: black;font-size: 120%;">(green, red_edge):</span></span>

<p>Calculate the Chlorophyll Reflectance Index.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>green</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Green band reflectance.</p>
<p style="margin-left: 2em;"><b>red_edge</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Red-edge band reflectance.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\mathrm{CRI}=\frac{1}{\rho_{\mathrm{green}}}-\frac{1}{\rho_{\mathrm{re}}}
$$


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>&rho;<sub>green</sub></b>: green band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>re</sub></b>: red-edge band reflectance.</p>
<p style="margin-left: 2em;">Green reflectance falls and red-edge reflectance rises as chlorophyll increases, so the two reciprocals pull apart. Positions where either band is 0 are set to -9999.</p>


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.rsvi import index

green = [0.10, 0.14, 0.19, 0.24, 0.28]
red_edge = [0.15, 0.22, 0.34, 0.45, 0.52]
cri = index.CRI(green, red_edge)
print(cri.round(2))
```

```text
[3.33 2.6  2.32 1.94 1.65]
```
