---
title: CI
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.rsvi.CI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">CI</span><span style="font-style: italic; color: black;font-size: 120%;">(nir, red_edge):</span></span>

<p>Calculate the Chlorophyll Index.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>nir</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Near-infrared band reflectance.</p>
<p style="margin-left: 2em;"><b>red_edge</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Red-edge band reflectance.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\mathrm{CI}=\frac{\rho_{\mathrm{nir}}}{\rho_{\mathrm{re}}}-1
$$


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>&rho;<sub>nir</sub></b>: near-infrared band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>re</sub></b>: red-edge band reflectance.</p>
<p style="margin-left: 2em;">The ratio form keeps its response linear in chlorophyll over a wider range than the normalized difference. Positions where the red-edge band is 0 are set to -9999.</p>


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">Gitelson A A, Gritz Y, Merzlyak M N. Relationships between leaf chlorophyll content and spectral reflectance and algorithms for non-destructive chlorophyll assessment in higher plant leaves[J]. Journal of Plant Physiology, 2003, 160(3): 271-282.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.rsvi import index

nir = [0.32, 0.45, 0.58, 0.66, 0.71]
red_edge = [0.15, 0.22, 0.34, 0.45, 0.52]
ci = index.CI(nir, red_edge)
print(ci.round(2))
```

```text
[1.13 1.05 0.71 0.47 0.37]
```
