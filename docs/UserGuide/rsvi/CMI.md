---
title: CMI
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.rsvi.CMI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">CMI</span><span style="font-style: italic; color: black;font-size: 120%;">(ndvi, ndmi):</span></span>

<p>Calculate the Combustible Material Index.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>ndvi</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Normalized difference vegetation index.</p>
<p style="margin-left: 2em;"><b>ndmi</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Normalized difference moisture index.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\mathrm{CMI}=\mathrm{NDVI}-\mathrm{NDMI}
$$


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>&rho;<sub>NDVI</sub></b>: normalized difference vegetation index.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>NDMI</sub></b>: normalized difference moisture index.</p>
<p style="margin-left: 2em;">Lots of fuel and little water in it gives a high value, which is the condition fire models care about. Missing values propagate; no division is involved.</p>


<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.rsvi import index

ndvi = [0.60, 0.58, 0.49, 0.37, 0.26]
ndmi = [0.28, 0.25, 0.20, 0.15, 0.10]
cmi = index.CMI(ndvi, ndmi)
print(cmi.round(2))
```

```text
[0.32 0.33 0.29 0.22 0.16]
```
