---
title: NDWI
date: 2026-08-15
---

<p style="font-size: 120%;font-weight: bold;">gma.rsvi.NDWI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">NDWI</span><span style="font-style: italic; color: black;font-size: 120%;">(green, nir):</span></span>

<p>Calculate the Normalized Difference Water Index.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>green</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Green light band data.</p>
<p style="margin-left: 2em;"><b>nir</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Near-infrared band data.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\mathrm{NDWI}=\frac{\rho_{\mathrm{green}}-\rho_{\mathrm{nir}}}
{\rho_{\mathrm{green}}+\rho_{\mathrm{nir}}}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>&rho;<sub>green</sub></b>: green band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>nir</sub></b>: near-infrared band reflectance.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.rsvi import index

green = [0.10, 0.14, 0.19, 0.24, 0.28]
nir = [0.32, 0.45, 0.58, 0.66, 0.71]
ndwi = index.NDWI(green, nir)
print(ndwi.round(3))
```

```text
[-0.524 -0.525 -0.506 -0.467 -0.434]
```
