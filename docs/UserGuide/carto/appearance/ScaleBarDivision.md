---
title: ScaleBarDivision
date: 2026-12-21
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.appearance.ScaleBarDivision</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">ScaleBarDivision</span></span>

<p><img src="/img/carto/scalebar_division.png" width="300"></p>
<p>A single line with marks, the first division subdivided.</p>

<p>The full parameter set this member takes, with the defaults of</p>
<p>the member:</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>unit</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'km'</span>. </p>
<p style="margin-left: 4em;">The distance unit of the bar. It is drawn at the right end, and it also decides how</p>
<p style="margin-left: 4em;">the bar length is measured on the map frame.</p>
<p style="margin-left: 2em;"><b>decimals</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 1</span>. </p>
<p style="margin-left: 4em;">The decimals of the labels.</p>
<p style="margin-left: 2em;"><b>pad</b> = <code style="text-indent: 0em;">float or list</code>. <span style="color:#48566B;"> Default 0.02</span>. </p>
<p style="margin-left: 4em;">The gap between the ticks and their labels, then between the bar and the unit.</p>
<p style="margin-left: 2em;"><b>length</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.3</span>. </p>
<p style="margin-left: 4em;">The bar length, as a fraction of the map frame width.</p>
<p style="margin-left: 2em;"><b>height</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.12</span>. </p>
<p style="margin-left: 4em;">The mark height, as a fraction of the bar length.</p>
<p style="margin-left: 2em;"><b>divisions</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 4</span>. </p>
<p style="margin-left: 4em;">The number of divisions of the bar.</p>
<p style="margin-left: 2em;"><b>subdivisions</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 2</span>. </p>
<p style="margin-left: 4em;">The cells the first division is split into, 0 keeps it undivided. Only the first</p>
<p style="margin-left: 4em;">division is ever subdivided, as in most printed maps.</p>
<p style="margin-left: 2em;"><b>marks</b> = <code style="text-indent: 0em;">dict</code>. <span style="color:#48566B;"> Default {'division': 1.0, 'subdivision': 0.6}</span>. </p>
<p style="margin-left: 4em;">The mark heights of the main divisions and of the subdivisions, as fractions of the</p>
<p style="margin-left: 4em;">bar height.</p>
<p style="margin-left: 2em;"><b>midpoint</b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default False</span>. </p>
<p style="margin-left: 4em;">Whether to draw one extra short mark at the middle of the first division.</p>
<p style="margin-left: 2em;"><b>numbers</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'divisions'</span>. </p>
<p style="margin-left: 4em;">The labels to show, one of 'divisions', 'ends' and 'none'.</p>
<p style="margin-left: 2em;"><b>labels</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'above'</span>. </p>
<p style="margin-left: 4em;">The side of the labels, one of 'above' and 'below'.</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Other parameters passed to TextStyles, such as family, size and color.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds = [93.9, 39.4, 94.1, 39.6])
ma = mf.add_appearance(inres.ScaleBar.Division, app_kwargs = {'midpoint': True})
print(ma)
```

```text
<MapAppearance:scale bar-ScaleBarDivision>
```

## Related

<p><a href="./ScaleBar.html">ScaleBar</a>: the catalog every built-in
<p>member sits in. <a href="./Appearance.html">Appearance</a>: the contract
<p>behind every appearance. <a href="/docs/UserGuide/carto/MapFrame.html">MapFrame</a>:
<p>where an appearance is placed.</p>
