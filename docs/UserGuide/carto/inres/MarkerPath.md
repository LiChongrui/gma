---
title: MarkerPath
date: 2026-12-21
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.inres.MarkerPath</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[instance] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">MarkerPath</span></span>

<p>Catalog of the built-in marker shapes. Every member is a marker class, so instantiate the member where matplotlib takes a marker, or give the instance to <code>pointmarkers</code> of a geometry style.</p>
<p>Main entry: <code>from gma.carto import inres</code>.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Members:</p>

|Style|Shape|
|---|---|
|<a href="./MarkerFlower.html"><img src="/img/carto/marker_flower.png" width="90"><br><strong>Flower</strong></a>|A flower, a ring of petals around a shared centre.|
|<a href="./MarkerGear.html"><img src="/img/carto/marker_gear.png" width="90"><br><strong>Gear</strong></a>|A gear wheel, teeth of a given count around a ring.|
|<a href="./MarkerHeart.html"><img src="/img/carto/marker_heart.png" width="90"><br><strong>Heart</strong></a>|A heart, two lobes at the top and a point at the bottom.|
|<a href="./MarkerInfinity.html"><img src="/img/carto/marker_infinity.png" width="90"><br><strong>Infinity</strong></a>|An infinity sign, the lemniscate of Gerono.|
|<a href="./MarkerPin.html"><img src="/img/carto/marker_pin.png" width="90"><br><strong>Pin</strong></a>|A map pin, a round head over a tapering tail that ends in a tip.|
|<a href="./MarkerSpiral.html"><img src="/img/carto/marker_spiral.png" width="90"><br><strong>Spiral</strong></a>|A spiral, the radius grows with the angle.|
|<a href="./MarkerStar.html"><img src="/img/carto/marker_star.png" width="90"><br><strong>Star</strong></a>|A star, the points alternate between an outer and an inner radius.|

<p>Each picture is the real output of the member with its default parameters. The parameters of a member are on its own page.</p>

## Shared parameters

<p>Every shape declares the two parameters below in MarkerPathBase, the base class of all of them. A member passes them through its own <code>**kwargs</code>.</p>

<p style="margin-left: 2em;"><b>size</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 1.0</span>. </p>
<p style="margin-left: 4em;">The extent of the shape, from its centre to the farthest vertex. A custom marker is rescaled to the marker box when it is drawn, so the drawn size comes from pointsizes of the geometry style, not here.</p>
<p style="margin-left: 2em;"><b>rotate</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.0</span>. </p>
<p style="margin-left: 4em;">The rotation in degrees, counter clockwise from the upright shape.</p>

## Custom

<p>Subclass <code>MarkerPathBase</code>, implement <code>_build_</code> to return a <code>matplotlib.path.Path</code>, then pass the class to <code>register_marker</code>. The class name is the key, the same rule as the built-in catalog, so <code>pointmarkers = "MarkerDiamond"</code> finds it.</p>

```python
import numpy as np
from matplotlib.path import Path
from gma.carto import inres

class MarkerDiamond(inres.MarkerPathBase):
    def _build_(self):
        vertices = np.array([[0.0, 1.0], [0.6, 0.0], [0.0, -1.0],
                             [-0.6, 0.0], [0.0, 1.0]])
        codes = [Path.MOVETO] + [Path.LINETO] * 4
        return Path(vertices, codes)

inres.register_marker(MarkerDiamond)
print(MarkerDiamond(), MarkerDiamond(rotate = 45).vertices.shape)
```

```text
Diamond (5, 2)
```

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.carto import inres
from gma.carto.plot import GeometryStyles

markers = [inres.MarkerPath.Heart(), inres.MarkerPath.Star(points = 6)]
styles = GeometryStyles(pointmarkers = markers, pointsizes = [40, 60])
print(styles.info['pointmarkers'].to_list())
```

```text
[Heart, Star]
```

## Related

<p><a href="/docs/UserGuide/carto/GeometryStyles.html">GeometryStyles</a>: where <code>pointmarkers</code> takes a shape.</p>
<p><a href="/docs/UserGuide/carto/MapFrame.html">MapFrame</a>: where the styled features are drawn.</p>
<p><a href="./WorldLayer.html">WorldLayer</a>: the other built-in resource besides a marker shape.</p>

