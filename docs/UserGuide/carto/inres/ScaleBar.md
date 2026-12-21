---
title: ScaleBar
date: 2026-12-21
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.inres.ScaleBar</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[instance] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">ScaleBar</span></span>

<p>Catalog of the built-in scale bar appearances. Every member is an appearance</p>
<p>class, so give the member itself (not an instance) to <code>MapFrame.add_appearance</code>,</p>
<p>or pass the extra parameters through <code>app_kwargs</code> of that method.</p>
<p>Main entry: <code>from gma.carto import inres</code>.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Members:</p>
<p style="margin-left: 2em;"><b>Ticks</b>: <code style="text-indent: 0em;">ScaleBarTicks</code>. </p>
<p style="margin-left: 4em;">A scale line with two main ticks on the ends and one minor tick in between.</p>
<p style="margin-left: 2em;"><b>Alternating</b>: <code style="text-indent: 0em;">ScaleBarAlternating</code>. </p>
<p style="margin-left: 4em;">Alternating blocks in the colors pair, the first division split into cells.</p>
<p style="margin-left: 2em;"><b>DoubleAlternating</b>: <code style="text-indent: 0em;">ScaleBarDoubleAlternating</code>. </p>
<p style="margin-left: 4em;">Two rows of alternating blocks, the lower row in reverse colors.</p>
<p style="margin-left: 2em;"><b>Hollow</b>: <code style="text-indent: 0em;">ScaleBarHollow</code>. </p>
<p style="margin-left: 4em;">A white block with a black outline, divided at the main divisions.</p>
<p style="margin-left: 2em;"><b>Stepped</b>: <code style="text-indent: 0em;">ScaleBarStepped</code>. </p>
<p style="margin-left: 4em;">One folded line whose top edge steps between the full and half height.</p>
<p style="margin-left: 2em;"><b>Division</b>: <code style="text-indent: 0em;">ScaleBarDivision</code>. </p>
<p style="margin-left: 4em;">A single baseline with marks, the first division split into short marks.</p>
<p style="margin-left: 2em;"><b>DoubleDivision</b>: <code style="text-indent: 0em;">ScaleBarDoubleDivision</code>. </p>
<p style="margin-left: 4em;">Two parallel lines, with the marks drawn between them.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional (every member):</p>
<p style="margin-left: 2em;"><b>unit</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'km'</span>. </p>
<p style="margin-left: 4em;">The distance unit of the bar. It is drawn at the right end of the bar, and</p>
<p style="margin-left: 4em;">it also decides how the bar length is measured on the map frame.</p>
<p style="margin-left: 2em;"><b>decimals</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 1</span>. </p>
<p style="margin-left: 4em;">The decimals of the tick labels.</p>
<p style="margin-left: 2em;"><b>pad</b> = <code style="text-indent: 0em;">float or list</code>. <span style="color:#48566B;"> Default 0.02</span>. </p>
<p style="margin-left: 4em;">The gap between the ticks and their labels, then between the bar and the unit.</p>
<p style="margin-left: 2em;"><b>length</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.3</span>. </p>
<p style="margin-left: 4em;">The bar length, as a fraction of the map frame width.</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Other parameters passed to <code>TextStyles</code>, such as family, size and color.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional (Ticks):</p>
<p style="margin-left: 2em;"><b>spindle</b> = <code style="text-indent: 0em;">float or list</code>. <span style="color:#48566B;"> Default 0.5</span>. </p>
<p style="margin-left: 4em;">The positions of the main ticks, as fractions of the bar length. The two ends</p>
<p style="margin-left: 4em;">are always ticked, so 0.5 makes a three step bar.</p>
<p style="margin-left: 2em;"><b>height</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.12</span>. </p>
<p style="margin-left: 4em;">The tick height, as a fraction of the bar length.</p>
<p style="margin-left: 2em;"><b>minor_ticks</b> = <code style="text-indent: 0em;">dict</code>. <span style="color:#48566B;"> Default {'position': [0.25, 0.75], 'height': 0.08}</span>. </p>
<p style="margin-left: 4em;">The positions and the height of the minor ticks. Height is again a fraction</p>
<p style="margin-left: 4em;">of the bar length.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional (the six block and line members):</p>
<p style="margin-left: 2em;"><b>height</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.12, or 0.08 for DoubleDivision</span>. </p>
<p style="margin-left: 4em;">The bar height, as a fraction of the bar length.</p>
<p style="margin-left: 2em;"><b>divisions</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 4</span>. </p>
<p style="margin-left: 4em;">The number of divisions of the bar.</p>
<p style="margin-left: 2em;"><b>subdivisions</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 2, or 0 for Hollow, Stepped and DoubleDivision</span>. </p>
<p style="margin-left: 4em;">The cells the first division is split into, 0 keeps it undivided. Only the</p>
<p style="margin-left: 4em;">first division is ever subdivided, as in most printed maps.</p>
<p style="margin-left: 2em;"><b>colors</b> = <code style="text-indent: 0em;">tuple of two str</code>. <span style="color:#48566B;"> Default ('black', 'white')</span>. </p>
<p style="margin-left: 4em;">The fill colors, the first one is used by the first cell.</p>
<p style="margin-left: 2em;"><b>numbers</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'divisions'</span>. </p>
<p style="margin-left: 4em;">The labels to show, one of 'divisions', 'ends' and 'none'.</p>
<p style="margin-left: 2em;"><b>labels</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'above'</span>. </p>
<p style="margin-left: 4em;">The side of the labels, one of 'above' and 'below'.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional (Division and DoubleDivision):</p>
<p style="margin-left: 2em;"><b>marks</b> = <code style="text-indent: 0em;">dict</code>. <span style="color:#48566B;"> Default {'division': 1.0, 'subdivision': 0.6}</span>. </p>
<p style="margin-left: 4em;">The mark heights of the main divisions and of the subdivisions, as fractions</p>
<p style="margin-left: 4em;">of the bar height.</p>
<p style="margin-left: 2em;"><b>midpoint</b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default False</span>. </p>
<p style="margin-left: 4em;">Whether to draw one extra short mark at the middle of the first division.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional (Stepped):</p>
<p style="margin-left: 2em;"><b>step</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.5</span>. </p>
<p style="margin-left: 4em;">The height of the lowered cells, as a fraction of the bar height.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds = [93.9, 39.4, 94.1, 39.6])
ma = mf.add_appearance(inres.ScaleBar.Alternating, loc = (0.04, 0.08),
                       app_kwargs = {'divisions': 4, 'subdivisions': 2})
mb = mf.add_appearance(inres.ScaleBar.DoubleDivision, loc = (0.04, 0.02),
                       app_kwargs = {'divisions': 5, 'unit': 'km'})
print(ma)
print(mb)
```

```text
<MapAppearance:scale bar-ScaleBarAlternating>
<MapAppearance:scale bar-ScaleBarDoubleDivision>
```
