---
title: CompassRose
date: 2026-12-21
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.appearance.CompassRose</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">CompassRose</span><span style="font-style: italic; color: black;font-size: 130%;">(texts = <span style="color:#48566B">['N', 'W', 'S', 'E']</span>, poly_size = <span style="color:#48566B">2.5</span>, pad = <span style="color:#48566B">0.2</span>, **kwargs):</span></span>

<p>An eight point rose, labelled north, west, south and east.</p>
<p><img src="/img/carto/compass_rose.png" width="150"></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>texts</b> = <code style="text-indent: 0em;">list of four str</code>. <span style="color:#48566B;"> Default ['N', 'W', 'S', 'E']</span>. </p>
<p style="margin-left: 4em;">The four labels, in the order north, west, south and east.</p>
<p style="margin-left: 2em;"><b>poly_size</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 2.5</span>. </p>
<p style="margin-left: 4em;">The width of the arrow head, as a multiple of the text width.</p>
<p style="margin-left: 2em;"><b>pad</b> = <code style="text-indent: 0em;">float or list</code>. <span style="color:#48566B;"> Default 0.2</span>. </p>
<p style="margin-left: 4em;">The gap between the text and the shape, then between the other texts.</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Other parameters of TextStyles, such as family, size and color.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds = [93.9, 39.4, 94.1, 39.6])
ma = mf.add_appearance(inres.Composs.Rose)
print(ma)
```

```text
<MapAppearance:compass-CompassRose>
```

## Related

<p><a href="./Composs.html">Composs</a>: the catalog every built-in member sits in.</p>
<p><a href="./Appearance.html">Appearance</a>: the contract behind every appearance.</p>
<p><a href="/docs/UserGuide/carto/MapFrame.html">MapFrame</a>: where an appearance is placed.</p>
