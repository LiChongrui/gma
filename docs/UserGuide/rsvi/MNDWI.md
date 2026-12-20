---
title: MNDWI
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.rsvi.MNDWI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">MNDWI</span><span style="font-style: italic; color: black;font-size: 120%;">(green, swir):</span></span>

<p>Calculate the Modified Normalized Difference Water Index.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>green</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Green band reflectance.</p>
<p style="margin-left: 2em;"><b>swir</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Short-wave infrared band reflectance.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\mathrm{MNDWI}=\frac{\rho_{\mathrm{green}}-\rho_{\mathrm{swir}}}
{\rho_{\mathrm{green}}+\rho_{\mathrm{swir}}}
$$


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>&rho;<sub>green</sub></b>: green band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>swir</sub></b>: short-wave infrared band reflectance.</p>
<p style="margin-left: 2em;">The index is computed elementwise on arrays of identical shape; positions where the denominator is 0 are set to the nodata value (-9999).</p>


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.rsvi import index

green = [0.10, 0.14, 0.19, 0.24, 0.28]
swir = [0.18, 0.22, 0.30, 0.38, 0.45]
mndwi = index.MNDWI(green, swir)
print(mndwi.round(3))
```

```text
[-0.286 -0.222 -0.224 -0.226 -0.233]
```
