---
title: NDBI
date: 2026-08-15
---

<p style="font-size: 120%;font-weight: bold;">gma.rsvi.NDBI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">NDBI</span><span style="font-style: italic; color: black;font-size: 120%;">(nir, swir):</span></span>

<p>Calculate the Normalized Differnce Building Index.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>nir</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Near-infrared band data.</p>
<p style="margin-left: 2em;"><b>swir</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Short-wave red band data.</p>
## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\mathrm{NDBI}=\frac{\rho_{\mathrm{swir}}-\rho_{\mathrm{nir}}}
{\rho_{\mathrm{swir}}+\rho_{\mathrm{nir}}}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>&rho;<sub>nir</sub></b>: near-infrared band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>swir</sub></b>: short-wave infrared band reflectance.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>
