---
title: VSWI
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.rsvi.VSWI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">VSWI</span><span style="font-style: italic; color: black;font-size: 120%;">(ndvi, lst):</span></span>

<p>Calculate the Vegetation Supply Water Index.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>ndvi</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Normalized difference vegetation index.</p>
<p style="margin-left: 2em;"><b>lst</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Land surface temperature (K).</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\mathrm{VSWI}=\frac{\mathrm{NDVI}}{\mathrm{LST}}
$$


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>&rho;<sub>NDVI</sub></b>: normalized difference vegetation index.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>LST</sub></b>: land surface temperature (K).</p>
<p style="margin-left: 2em;">A pixel that is green but still hot is short of water, so the ratio drops. Positions where LST is 0 are set to -9999.</p>


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.rsvi import index

ndvi = [0.60, 0.58, 0.49, 0.37, 0.26]
lst = [312.0, 309.5, 307.0, 305.5, 303.0]
vswi = index.VSWI(ndvi, lst)
print(vswi.round(5))
```

```text
[0.00192 0.00187 0.0016  0.00121 0.00086]
```
