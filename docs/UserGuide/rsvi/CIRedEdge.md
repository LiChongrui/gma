---
title: CIRedEdge
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.rsvi.CIRedEdge</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">CIRedEdge</span><span style="font-style: italic; color: black;font-size: 120%;">(red_edge, red):</span></span>

<p>Calculate the Red-Edge Chlorophyll Index.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>red_edge</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Red-edge band reflectance.</p>
<p style="margin-left: 2em;"><b>red</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Red band reflectance.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\mathrm{CIRedEdge}=\frac{\rho_{\mathrm{re}}-\rho_{\mathrm{red}}}
{\rho_{\mathrm{re}}+\rho_{\mathrm{red}}}
$$


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>&rho;<sub>re</sub></b>: red-edge band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>red</sub></b>: red band reflectance.</p>
<p style="margin-left: 2em;">The red edge sits between the red absorption and the near-infrared reflection of leaves, so the index follows chlorophyll content more closely than NDVI at high cover.</p>


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.rsvi import index

red_edge = [0.15, 0.22, 0.34, 0.45, 0.52]
red = [0.08, 0.12, 0.20, 0.30, 0.42]
ci_re = index.CIRedEdge(red_edge, red)
print(ci_re.round(3))
```

```text
[0.304 0.294 0.259 0.2   0.106]
```
