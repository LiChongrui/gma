---
title: PCI
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.PCI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">PCI</span><span style="font-style: italic; color: black;font-size: 120%;">(pre, axis = <span style="color:#48566B">None</span>, scale = <span style="color:#48566B">1</span>, periodicity = <span style="color:#48566B">12</span>):</span></span>

<p>Calculates the Precipitation Concentration Index.</p>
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
PCI = \frac{\displaystyle\sum_{i=1}^{n} P_i^{2}}
           {\displaystyle\left(\sum_{i=1}^{n} P_i\right)^{2}}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>P<sub>i</sub></b>: precipitation of the i-th period within the year
(mm); <b>n</b>: number of periods in one year.</p>
<p style="margin-left: 2em;">The result is a <b>ratio</b>: it grows with the concentration of the
precipitation in fewer periods. Multiply by 100 to obtain the percentage usually reported.</p>
<p style="margin-left: 2em;"><b>Reference</b>: Oliver (1980); De Luis et al. (1997).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">array</code></p>
<p style="margin-left: 4em;">The result, in percent. The index scales down the data on the axis, so there is one value per periodicity and data shorter than one periodicity is not computed.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">De Luis M, González-Hidalgo J C, Raventós J, et al. Distribución espacial de la concentración y agresividad de la lluvia en el territorio de la Comunidad Valenciana[J]. Cuaternario y Geomorfología, 1997, 11: 33-44.</p>
<p style="text-indent: 2em;">Oliver J E. Monthly precipitation distribution: a comparative index[J]. Professional Geographer, 1980, 32: 300-309.</p>

## Example

```python
from gma import sample_data
from gma.climet import index

d = sample_data.get('monthly')
pre = d.data['pr']
pci = index.PCI(pre)
print(pci.round(2)[:5])
print('mean %.2f' % pci.mean())
```

```text
[12.96 13.57 13.52 11.24 12.48]
mean 11.95
```
