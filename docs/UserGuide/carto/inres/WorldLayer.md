---
title: WorldLayer
date: 2026-12-20
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.inres.WorldLayer</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[instance] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">WorldLayer</span></span>

<p>The built-in world base layers of gma, all opened from the 50m world file</p>
<p>geodatabase shipped with the package and in WGS 84. Each member is a property</p>
<p>that returns a fresh <code>Layer</code>, so it can be given to</p>
<p><code>MapFrame.add_vector</code> directly.</p>
<p>Main entry: <code>from gma.carto import inres</code>.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Members:</p>
<p style="margin-left: 2em;"><b>Country</b>: <code style="text-indent: 0em;">Layer</code>. </p>
<p style="margin-left: 4em;">GMA_World_Country_50m, 239 country polygons.</p>
<p style="margin-left: 2em;"><b>Land</b>: <code style="text-indent: 0em;">Layer</code>. </p>
<p style="margin-left: 4em;">GMA_World_Land_50m, the land polygons.</p>
<p style="margin-left: 2em;"><b>Ocean</b>: <code style="text-indent: 0em;">Layer</code>. </p>
<p style="margin-left: 4em;">GMA_World_Ocean_50m, the ocean polygons.</p>
<p style="margin-left: 2em;"><b>River</b>: <code style="text-indent: 0em;">Layer</code>. </p>
<p style="margin-left: 4em;">GMA_World_River_50m, the river lines.</p>
<p style="margin-left: 2em;"><b>Lake</b>: <code style="text-indent: 0em;">Layer</code>. </p>
<p style="margin-left: 4em;">GMA_World_Lake_50m, 412 lake polygons.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.carto import inres

cny = inres.WorldLayer.Country
lake = inres.WorldLayer.Lake
print(cny.name, len(cny), cny.gtype)
print(lake.name, len(lake), lake.gtype)
```

```text
GMA_World_Country_50m 239 MultiPolygon
GMA_World_Lake_50m 412 MultiPolygon
```
