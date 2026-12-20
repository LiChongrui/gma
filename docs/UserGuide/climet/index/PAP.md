---
title: PAP
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.PAP</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">PAP</span><span style="font-style: italic; color: black;font-size: 120%;">(pre, axis = <span style="color:#48566B">None</span>, scale = <span style="color:#48566B">1</span>, periodicity = <span style="color:#48566B">12</span>):</span></span>

<p>Calculates the fluctuation of precipitation to multi-year averages.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>pre</b>: <code style="text-indent: 0em;">array</code>.</p>
<p style="margin-left: 4em;">Precipitation (mm).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default None</span>.</p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data is expanded to 1 dimension for calculation.</p>
<p style="margin-left: 2em;"><b>scale</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default 1</span>.</p>
<p style="margin-left: 4em;">Accumulation window along the axis, e.g. 1, 3 or 12.</p>
<p style="margin-left: 2em;"><b>periodicity</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default 12</span>.</p>
<p style="margin-left: 4em;">Periodicity of the data, e.g. 12 for a monthly series.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
PAP_i = \frac{P_i - \bar{P}_i}{\bar{P}_i}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>P<sub>i</sub></b>: precipitation of the period (mm);
<b>P&#772;<sub>i</sub></b>: long-term mean precipitation of the same calendar period (mm).</p>
<p style="margin-left: 2em;">The result is a <b>ratio</b>: 0 means the period is at its long-term
mean, positive values are wetter and negative values drier. Multiply by 100 to obtain a
percentage.</p>
<p style="margin-left: 2em;"><b>Reference</b>: GB/T 20481-2017, Appendix A.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">array</code></p>
<p style="margin-left: 4em;">The result, as a ratio: 0 at the long-term mean of the period, positive wetter and negative drier.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">GB/T 20481-2017. Grades of meteorological drought, Appendix A. Beijing: Standards Press of China, 2017.</p>

## Example

```python
from gma import sample_data
from gma.climet import index

d = sample_data.get('monthly')
pre = d.data['pr']
pap = index.PAP(pre)
print(pap.round(2)[:6])
print('mean %.3f' % pap.mean())
```

```text
[-0.03 -0.38  0.55 -0.75  1.45  0.11]
mean 0.000
```
