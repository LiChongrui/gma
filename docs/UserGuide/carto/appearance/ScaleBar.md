---
title: ScaleBar
date: 2026-12-21
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.inres.ScaleBar</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[instance] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">ScaleBar</span></span>

<p>Catalog of the built-in scale bar appearances. Every member is an appearance class, so</p>
<p>give the member itself (not an instance) to <code>MapFrame.add_appearance</code>, or</p>
<p>pass the extra parameters through <code>app_kwargs</code> of that method.</p>
<p>Main entry: <code>from gma.carto import inres</code>.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Members:</p>

|Style|Shape|
|---|---|
|<a href="./ScaleBarTicks.html"><img src="/img/carto/scalebar_ticks.png" width="300"><br><strong>Ticks</strong></a>|A scale line with a few ticks on the ends and in between.|
|<a href="./ScaleBarAlternating.html"><img src="/img/carto/scalebar_alternating.png" width="300"><br><strong>Alternating</strong></a>|A bar of alternating blocks, the first division subdivided.|
|<a href="./ScaleBarDoubleAlternating.html"><img src="/img/carto/scalebar_doublealternating.png" width="300"><br><strong>DoubleAlternating</strong></a>|Two rows of alternating blocks, the second row in reverse colors.|
|<a href="./ScaleBarHollow.html"><img src="/img/carto/scalebar_hollow.png" width="300"><br><strong>Hollow</strong></a>|An outlined bar with no fill, divided at the main divisions.|
|<a href="./ScaleBarStepped.html"><img src="/img/carto/scalebar_stepped.png" width="300"><br><strong>Stepped</strong></a>|A folded line that steps between the full and half bar height.|
|<a href="./ScaleBarDivision.html"><img src="/img/carto/scalebar_division.png" width="300"><br><strong>Division</strong></a>|A single line with marks, the first division subdivided.|
|<a href="./ScaleBarDoubleDivision.html"><img src="/img/carto/scalebar_doubledivision.png" width="300"><br><strong>DoubleDivision</strong></a>|Two parallel lines with the marks drawn between them.|

<p>Each picture is the real output of the member with its default</p>
<p>parameters. The parameters of a member are on its own page, the</p>
<p>three it shares with the rest are on ScaleBarBase.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds = [93.9, 39.4, 94.1, 39.6])
ma = mf.add_appearance(inres.ScaleBar.Alternating, loc = (0.04, 0.08),
                       app_kwargs = {'divisions': 5})
mb = mf.add_appearance(inres.ScaleBar.DoubleDivision, loc = (0.04, 0.02))
print(ma)
print(mb)
```

```text
<MapAppearance:scale bar-ScaleBarAlternating>
<MapAppearance:scale bar-ScaleBarDoubleDivision>
```

## Related

<p><a href="./Appearance.html">Appearance</a>: the contract behind every
<p>appearance, and how to register one of your own.
<p><a href="/docs/UserGuide/carto/MapFrame.html">MapFrame</a>: where an
<p>appearance is placed.</p>
