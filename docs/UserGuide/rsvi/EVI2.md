---
title: EVI2
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.rsvi.EVI2</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">EVI2</span><span style="font-style: italic; color: black;font-size: 120%;">(nir, red):</span></span>

<p>Calculate the Two-Band Enhanced Vegetation Index.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>nir</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Near-infrared band reflectance.</p>
<p style="margin-left: 2em;"><b>red</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Red band reflectance.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\mathrm{EVI2}=\frac{2.5\left(\rho_{\mathrm{nir}}-\rho_{\mathrm{red}}\right)}
{\rho_{\mathrm{nir}}+2.4\rho_{\mathrm{red}}+1}
$$


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>&rho;<sub>nir</sub></b>: near-infrared band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>red</sub></b>: red band reflectance.</p>
<p style="margin-left: 2em;">EVI without the blue band, so it needs one band less than EVI while keeping the resistance to soil and atmosphere. Positions where the denominator is 0 are set to -9999.</p>


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">Jiang Z, Huete A R, Didan K, et al. Development of a two-band enhanced vegetation index without a blue band[J]. Remote Sensing of Environment, 2008, 112(10): 3833-3845.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.rsvi import index

nir = [0.32, 0.45, 0.58, 0.66, 0.71]
red = [0.08, 0.12, 0.20, 0.30, 0.42]
evi2 = index.EVI2(nir, red)
print(evi2.round(3))
```

```text
[0.397 0.475 0.461 0.378 0.267]
```
