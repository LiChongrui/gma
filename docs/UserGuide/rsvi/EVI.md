---
title: EVI
date: 2026-08-15
---

<p style="font-size: 120%;font-weight: bold;">gma.rsvi.EVI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">EVI</span><span style="font-style: italic; color: black;font-size: 120%;">(blue, red, nir):</span></span>

<p>Calculate the Enhanced Vegetation Index.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>blue</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Blu-ray band data.</p>
<p style="margin-left: 2em;"><b>red</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">red-infrared band data.</p>
<p style="margin-left: 2em;"><b>nir</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Near-infrared band data.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\mathrm{EVI}=2.5\,
\frac{\rho_{\mathrm{nir}}-\rho_{\mathrm{red}}}
{\rho_{\mathrm{nir}}+6\rho_{\mathrm{red}}-7.5\rho_{\mathrm{blue}}+1}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>&rho;<sub>blue</sub></b>: blue band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>red</sub></b>: red band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>nir</sub></b>: near-infrared band reflectance.</p>
<p style="margin-left: 2em;">The constants 2.5, 6, 7.5, and the additive 1 follow the
configured EVI expression.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.rsvi import index

blue = [0.05, 0.07, 0.09, 0.11, 0.13]
red = [0.08, 0.12, 0.20, 0.30, 0.42]
nir = [0.32, 0.45, 0.58, 0.66, 0.71]
evi = index.EVI(blue, red, nir)
print(evi.round(3))
```

```text
[0.421 0.502 0.451 0.342 0.223]
```
