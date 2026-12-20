---
title: RMI
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.RMI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">RMI</span><span style="font-style: italic; color: black;font-size: 120%;">(pre, pet, axis = <span style="color:#48566B">None</span>, scale = <span style="color:#48566B">1</span>):</span></span>

<p>Calculates the Relative Moisture Index.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>pre</b>: <code style="text-indent: 0em;">array</code>.</p>
<p style="margin-left: 4em;">Precipitation (mm).</p>
<p style="margin-left: 2em;"><b>pet</b>: <code style="text-indent: 0em;">array</code>.</p>
<p style="margin-left: 4em;">Potential evapotranspiration (mm), same shape as pre.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default None</span>.</p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data is expanded to 1 dimension for calculation.</p>
<p style="margin-left: 2em;"><b>scale</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default 1</span>.</p>
<p style="margin-left: 4em;">Accumulation window along the axis, e.g. 1, 3 or 12.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
RMI_i = \frac{P_i}{ET_{0,i}}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>P<sub>i</sub></b>: precipitation of the period (mm);
<b>ET<sub>0,i</sub></b>: reference crop evapotranspiration of the same period (mm).</p>
<p style="margin-left: 2em;">The result is a <b>ratio</b>: 1 means that precipitation and
evapotranspiration are balanced, values above 1 indicate a water surplus and values below 1 a
water deficit.</p>
<p style="margin-left: 2em;"><b>Reference</b>: GB/T 20481-2017, Appendix B.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">array</code></p>
<p style="margin-left: 4em;">The result, same shape as the input.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">GB/T 20481-2017. Grades of meteorological drought, Appendix A. Beijing: Standards Press of China, 2017.</p>

## Example

```python
from gma import sample_data
from gma.climet import index

d = sample_data.get('monthly')
pre = d.data['pr']
pet = d.data['et0_fao']
rmi = index.RMI(pre, pet)
print(rmi.round(2)[:6])
print('mean %.3f' % rmi.mean())
```

```text
[-0.63 -0.85 -0.49 -0.95 -0.53 -0.76]
mean -0.714
```
