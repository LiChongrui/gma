---
title: NDVI
date: 2026-08-15
---

<p style="font-size: 120%;font-weight: bold;">gma.rsvi.NDVI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">NDVI</span><span style="font-style: italic; color: black;font-size: 120%;">(red, nir):</span></span>

<p>Calculate the Normalized Differnce Vegetation Index.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>red</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Red-infrared band data.</p>
<p style="margin-left: 2em;"><b>nir</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Near-infrared band data.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\mathrm{NDVI}=\frac{\rho_{\mathrm{nir}}-\rho_{\mathrm{red}}}
{\rho_{\mathrm{nir}}+\rho_{\mathrm{red}}}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>&rho;<sub>nir</sub></b>: near-infrared band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>red</sub></b>: red band reflectance.</p>
<p style="margin-left: 2em;">The index is computed elementwise on arrays of identical shape.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.rsvi import index

red = [0.08, 0.12, 0.20, 0.30, 0.42]
nir = [0.32, 0.45, 0.58, 0.66, 0.71]
ndvi = index.NDVI(red, nir)
print(ndvi.round(3))
```

```text
[0.6   0.579 0.487 0.375 0.257]
```
