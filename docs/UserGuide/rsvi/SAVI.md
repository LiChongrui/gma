---
title: SAVI
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.rsvi.SAVI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">SAVI</span><span style="font-style: italic; color: black;font-size: 120%;">(red, nir, l = <span style="color:#48566B">0.5</span>):</span></span>

<p>Calculate the Soil Adjusted Vegetation Index.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>red</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Red band reflectance.</p>
<p style="margin-left: 2em;"><b>nir</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Near-infrared band reflectance.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>l </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.5</span>. </p>
<p style="margin-left: 4em;">Soil adjustment factor, usually 0.5 for intermediate vegetation cover, 1.0 for sparse cover and 0.25 for dense cover.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\mathrm{SAVI}=\frac{(1+l)\left(\rho_{\mathrm{nir}}-\rho_{\mathrm{red}}\right)}
{\rho_{\mathrm{nir}}+\rho_{\mathrm{red}}+l}
$$


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>&rho;<sub>l</sub></b>: soil adjustment factor.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>nir</sub></b>: near-infrared band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>red</sub></b>: red band reflectance.</p>
<p style="margin-left: 2em;">The factor l shifts the vegetation line towards the origin so that the soil line collapses onto it; l = 0 gives NDVI back. Positions where the denominator is 0 are set to -9999.</p>


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">Huete A R. A soil-adjusted vegetation index (SAVI)[J]. Remote Sensing of Environment, 1988, 25(3): 295-309.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.rsvi import index

red = [0.08, 0.12, 0.20, 0.30, 0.42]
nir = [0.32, 0.45, 0.58, 0.66, 0.71]
savi = index.SAVI(red, nir, l = 0.25)
print(savi.round(3))
```

```text
[0.462 0.503 0.461 0.372 0.263]
```
