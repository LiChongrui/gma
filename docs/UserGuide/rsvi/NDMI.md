---
title: NDMI
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.rsvi.NDMI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">NDMI</span><span style="font-style: italic; color: black;font-size: 120%;">(nir, swir):</span></span>

<p>Calculate the Normalized Difference Moisture Index.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>nir</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Near-infrared band reflectance.</p>
<p style="margin-left: 2em;"><b>swir</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Short-wave infrared band reflectance.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\mathrm{NDMI}=\frac{\rho_{\mathrm{nir}}-\rho_{\mathrm{swir}}}
{\rho_{\mathrm{nir}}+\rho_{\mathrm{swir}}}
$$


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>&rho;<sub>nir</sub></b>: near-infrared band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>swir</sub></b>: short-wave infrared band reflectance.</p>
<p style="margin-left: 2em;">Water absorbs short-wave infrared strongly, so the index rises with canopy water content. Positions where the denominator is 0 are set to -9999.</p>


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.rsvi import index

nir = [0.32, 0.45, 0.58, 0.66, 0.71]
swir = [0.18, 0.22, 0.30, 0.38, 0.45]
ndmi = index.NDMI(nir, swir)
print(ndmi.round(3))
```

```text
[0.28  0.343 0.318 0.269 0.224]
```
