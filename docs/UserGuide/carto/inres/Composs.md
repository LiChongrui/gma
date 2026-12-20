---
title: Composs
date: 2026-12-20
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.inres.Composs</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[instance] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Composs</span></span>

<p>Catalog of the built-in compass appearances. Every member is an appearance</p>
<p>class, so give the member itself (not an instance) to <code>MapFrame.add_appearance</code>.</p>
<p>Main entry: <code>from gma.carto import inres</code>.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Members:</p>
<p style="margin-left: 2em;"><b>Normal1</b>: <code style="text-indent: 0em;">CompassNormal1</code>. </p>
<p style="margin-left: 4em;">A single north arrow labelled 'N'. It is the default compass of a map frame.</p>
<p style="margin-left: 2em;"><b>Normal2</b>: <code style="text-indent: 0em;">CompassNormal2</code>. </p>
<p style="margin-left: 4em;">Two crossed arrows: the north half is filled black and the other half white.</p>
<p style="margin-left: 2em;"><b>Normal3</b>: <code style="text-indent: 0em;">CompassNormal3</code>. </p>
<p style="margin-left: 4em;">A four-armed star rose labelled 'N', 'W', 'S' and 'E', one lacquer black,</p>
<p style="margin-left: 4em;">one white per arm.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>texts</b> = <code style="text-indent: 0em;">str or list</code>. <span style="color:#48566B;"> Default 'N'</span>. </p>
<p style="margin-left: 4em;">The direction text painted above the arrows. Normal1 and Normal2 keep the</p>
<p style="margin-left: 4em;">first item only, Normal3 takes four items.</p>
<p style="margin-left: 2em;"><b>poly_size</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 2.5</span>. </p>
<p style="margin-left: 4em;">Width of the arrow head, as a multiple of the text width.</p>
<p style="margin-left: 2em;"><b>pad</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.2</span>. </p>
<p style="margin-left: 4em;">The gap between the text and the arrow head.</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Other parameters passed to <code>TextStyles</code>, such as family, size and color.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds = [93.9, 39.4, 94.1, 39.6])
ma = mf.add_appearance(inres.Composs.Normal2)
print(ma)
```

```text
<MapAppearance:compass-CompassNormal2>
```
