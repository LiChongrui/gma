---
title: Composs
date: 2026-12-21
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.inres.Composs</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[instance] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Composs</span></span>

<p>Catalog of the built-in compass appearances. Every member is an appearance</p>
<p>class, so give the member itself (not an instance) to <code>MapFrame.add_appearance</code>,</p>
<p>or pass the extra parameters through <code>app_kwargs</code> of that method.</p>
<p>Main entry: <code>from gma.carto import inres</code>.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Members:</p>
<p style="margin-left: 2em;"><b>Arrow</b>: <code style="text-indent: 0em;">CompassArrow</code>. </p>
<p style="margin-left: 4em;">A single north arrow in two tones, black on one side and white on the other,</p>
<p style="margin-left: 4em;">labelled 'N'. It is the default compass of a map frame.</p>
<p style="margin-left: 2em;"><b>Star</b>: <code style="text-indent: 0em;">CompassStar</code>. </p>
<p style="margin-left: 4em;">A four point star labelled 'N'. Every point is black on one side of its axis</p>
<p style="margin-left: 4em;">and white on the other.</p>
<p style="margin-left: 2em;"><b>Rose</b>: <code style="text-indent: 0em;">CompassRose</code>. </p>
<p style="margin-left: 4em;">An eight point rose labelled 'N', 'W', 'S' and 'E', four arms black and four</p>
<p style="margin-left: 4em;">white.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional (every member):</p>
<p style="margin-left: 2em;"><b>texts</b> = <code style="text-indent: 0em;">str or list</code>. <span style="color:#48566B;"> Default 'N'</span>. </p>
<p style="margin-left: 4em;">The direction text of the compass. Arrow and Star use the first item only,</p>
<p style="margin-left: 4em;">Rose takes four items in the order north, west, south and east.</p>
<p style="margin-left: 2em;"><b>poly_size</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 2.5</span>. </p>
<p style="margin-left: 4em;">Width of the arrow head, as a multiple of the text width.</p>
<p style="margin-left: 2em;"><b>pad</b> = <code style="text-indent: 0em;">float or list</code>. <span style="color:#48566B;"> Default 0.2</span>. </p>
<p style="margin-left: 4em;">The gap between the text and the arrow head, then between the other texts.</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Other parameters passed to <code>TextStyles</code>, such as family, size and color.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds = [93.9, 39.4, 94.1, 39.6])
ma = mf.add_appearance(inres.Composs.Star)
mb = mf.add_appearance(inres.Composs.Rose, loc = (0.75, 0))
print(ma)
print(mb)
```

```text
<MapAppearance:compass-CompassStar>
<MapAppearance:compass-CompassRose>
```

## Custom

<p>Subclass <code>MapAppearanceBase</code> and register the class, see</p>
<p><a href="./Appearance.md">Appearance</a> for the full contract and a worked example of a</p>
<p>hand made compass.</p>
