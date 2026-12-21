---
title: CompassBullseye
date: 2026-12-21
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.appearance.CompassBullseye</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">CompassBullseye</span></span>

<p><img src="/img/carto/compass_bullseye.png" width="150"></p>
<p>Two concentric rings, drawn as outlines, around a solid arrow.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>texts</b> = <code style="text-indent: 0em;">str or list</code>. <span style="color:#48566B;"> Default 'N'</span>. </p>
<p style="margin-left: 4em;">The direction text of the compass. Every member but Rose uses the first item only,</p>
<p style="margin-left: 4em;">Rose takes four items in the order north, west, south and east.</p>
<p style="margin-left: 2em;"><b>poly_size</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 2.5</span>. </p>
<p style="margin-left: 4em;">The width of the arrow head, as a multiple of the text width.</p>
<p style="margin-left: 2em;"><b>pad</b> = <code style="text-indent: 0em;">float or list</code>. <span style="color:#48566B;"> Default 0.2</span>. </p>
<p style="margin-left: 4em;">The gap between the text and the shape, then between the other texts.</p>
<p style="margin-left: 2em;"><b>rings</b> = <code style="text-indent: 0em;">tuple of two float</code>. <span style="color:#48566B;"> Default (1.0, 0.72)</span>. </p>
<p style="margin-left: 4em;">The radii of the two rings, as multiples of the outer radius.</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Other parameters passed to TextStyles, such as family, size and color.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds = [93.9, 39.4, 94.1, 39.6])
ma = mf.add_appearance(inres.Composs.Bullseye, app_kwargs = {'rings': (1.0, 0.6)})
print(ma)
```

```text
<MapAppearance:compass-CompassBullseye>
```

## Related

<p><a href="./Composs.html">Composs</a>: the catalog every built-in
<p>member sits in. <a href="./Appearance.html">Appearance</a>: the contract
<p>behind every appearance. <a href="/docs/UserGuide/carto/MapFrame.html">MapFrame</a>:
<p>where an appearance is placed.</p>
