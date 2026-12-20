---
title: ScaleBar
date: 2026-12-20
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.inres.ScaleBar</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[instance] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">ScaleBar</span></span>

<p>Catalog of the built-in scale bar appearances. Every member is an appearance</p>
<p>class, so give the member itself (not an instance) to <code>MapFrame.add_appearance</code>.</p>
<p>Main entry: <code>from gma.carto import inres</code>.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Members:</p>
<p style="margin-left: 2em;"><b>Normal1</b>: <code style="text-indent: 0em;">ScaleBarNormal1</code>. </p>
<p style="margin-left: 4em;">A three step bar: two main ticks on the ends, one minor tick in the middle,</p>
<p style="margin-left: 4em;">the distances are measured on the map frame so the labels follow the bounds.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>unit</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'km'</span>. </p>
<p style="margin-left: 4em;">The distance unit of the bar. It is drawn at the right end of the bar, and</p>
<p style="margin-left: 4em;">it also decides how the bar length is measured on the map frame.</p>
<p style="margin-left: 2em;"><b>decimals</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 1</span>. </p>
<p style="margin-left: 4em;">The decimals of the tick labels.</p>
<p style="margin-left: 2em;"><b>pad</b> = <code style="text-indent: 0em;">float or list</code>. <span style="color:#48566B;"> Default 0.02</span>. </p>
<p style="margin-left: 4em;">The gap between the ticks and their labels, then between the bar and the unit.</p>
<p style="margin-left: 2em;"><b>length</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.3</span>. </p>
<p style="margin-left: 4em;">The bar length, as a fraction of the map frame width.</p>
<p style="margin-left: 2em;"><b>spindle</b> = <code style="text-indent: 0em;">float or list</code>. <span style="color:#48566B;"> Default 0.5</span>. </p>
<p style="margin-left: 4em;">The positions of the main ticks, as fractions of the bar length. The two ends</p>
<p style="margin-left: 4em;">are always ticked, so 0.5 makes a three step bar.</p>
<p style="margin-left: 2em;"><b>scale_height</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.12</span>. </p>
<p style="margin-left: 4em;">The tick height, as a fraction of the bar length.</p>
<p style="margin-left: 2em;"><b>minor_ticks</b> = <code style="text-indent: 0em;">dict</code>. <span style="color:#48566B;"> Default {'position': [0.25, 0.75], 'hight': 0.08}</span>. </p>
<p style="margin-left: 4em;">The positions and the height of the minor ticks. Height is again a fraction</p>
<p style="margin-left: 4em;">of the bar length.</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Other parameters passed to <code>TextStyles</code>, such as family, size and color.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds = [93.9, 39.4, 94.1, 39.6])
ma = mf.add_appearance(inres.ScaleBar.Normal1, loc = (0.04, 0.08))
print(ma)
```

```text
<MapAppearance:scale bar-ScaleBarNormal1>
```
