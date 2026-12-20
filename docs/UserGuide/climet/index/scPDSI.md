---
title: scPDSI
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.scPDSI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">scPDSI</span><span style="font-style: italic; color: black;font-size: 120%;">(pre, pet, awc, axis = <span style="color:#48566B">None</span>, calibration = <span style="color:#48566B">None</span>):</span></span>

<p>Calculates the self-calibrating Palmer Drought Severity Index.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>pre</b>: <code style="text-indent: 0em;">array</code>.</p>
<p style="margin-left: 4em;">Monthly precipitation (mm).</p>
<p style="margin-left: 2em;"><b>pet</b>: <code style="text-indent: 0em;">array</code>.</p>
<p style="margin-left: 4em;">Monthly potential evapotranspiration (mm).</p>
<p style="margin-left: 2em;"><b>awc</b>: <code style="text-indent: 0em;">float or array</code>.</p>
<p style="margin-left: 4em;">Available water capacity of the soil (mm).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default None</span>.</p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), the time axis is the first axis.</p>
<p style="margin-left: 2em;"><b>calibration</b> = <code style="text-indent: 0em;">list, slice or None</code>. <span style="color:#48566B"> Default None</span>.</p>
<p style="margin-left: 4em;">Calibration period, as a pair of whole-year indices on the folded year axis, both inclusive. Default(None) uses all data.</p>
<p style="margin-left: 2em;">The duration factors are fitted and the index is anchored on the calibration period, so that period has to end on December.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
Z_i &= K_i\left(P_i - \hat{P}_i\right) \\[4pt]
X_i &= p\,X_{i-1} + q\,Z_i
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>Z<sub>i</sub></b>: monthly moisture anomaly; <b>X<sub>i</sub></b>: the index state line; <b>p</b>, <b>q</b>: duration factors fitted on the calibration period.</p>
<p style="margin-left: 2em;">Palmer fixed the two coefficients at 0.897 and 1/3, which makes the index mean-preserving over a calibration that suits the climate it was built on. Wells et al. instead fit <b>p</b> and <b>q</b> on the calibration period so that the index spans the same range in any climate, which is what makes values from different regions comparable.</p>
<p style="margin-left: 2em;">Because the factors are fitted on the calibration period, they change with the series and the period. A period that ends in December keeps the monthly water balance on whole years.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">array</code></p>
<p style="margin-left: 4em;">The result.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">Wells N, Goddard S, Hayes M J. A self-calibrating Palmer Drought Severity Index[J]. Journal of Climate, 2004, 17(12): 2335-2351.</p>

## Example

```python
from gma import sample_data
from gma.climet import index

d = sample_data.get('monthly')
pre = d.data['pr']
pet = d.data['et0_fao']
sc = index.scPDSI(pre, pet, awc = 60)
print(sc.round(2)[:6])
print('mean %.2f' % sc.mean())
```

```text
[0.65 1.25 1.86 1.61 2.73 2.72]
mean -0.38
```
