---
title: BRI
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.rsvi.BRI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">BRI</span><span style="font-style: italic; color: black;font-size: 120%;">(nir, red):</span></span>

<p>Calculate the Band Ratio Index.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>nir</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Near-infrared band reflectance.</p>
<p style="margin-left: 2em;"><b>red</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Red band reflectance.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\mathrm{BRI}=\frac{\rho_{\mathrm{nir}}}{\rho_{\mathrm{red}}}
$$


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>&rho;<sub>nir</sub></b>: near-infrared band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>red</sub></b>: red band reflectance.</p>
<p style="margin-left: 2em;">The plain ratio of the two bands; it separates vegetation from bare soil but is more sensitive to haze and illumination than NDVI. Positions where the red band is 0 are set to -9999.</p>


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.rsvi import index

nir = [0.32, 0.45, 0.58, 0.66, 0.71]
red = [0.08, 0.12, 0.20, 0.30, 0.42]
bri = index.BRI(nir, red)
print(bri.round(2))
```

```text
[4.   3.75 2.9  2.2  1.69]
```
