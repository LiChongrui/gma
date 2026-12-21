---
title: Contents
date: 2026-12-21
---

`gma.carto` draws a map: one frame holds the axes, the layer stack and the decorations, and the style tables decide how the geometry and the labels look.

`MapFrame` opens the frame, `add_vector` and `add_raster` put a layer on it, `add_graticule`, `add_appearance` and `set_border` decorate it, and `savefig` of the frame axes writes it out. `GeometryStyles` and `TextStyles` are the two style tables; the `inres` namespace holds the marker shapes and the world base layers and datasets. The `appearance` section is the contract behind every decoration plus the catalogs of the built-in compasses and scale bars, so you can pick one or add a compass of your own, see [Appearance](/docs/UserGuide/carto/appearance/Appearance.html).

For multi-panel figures, zoom windows and one region under two projections, see [Layout Patterns](/docs/UserGuide/carto/LayoutPatterns.html).

|Item|Type|Description|
|---|---|---|
|[carto.MapFrame](/docs/UserGuide/carto/MapFrame.html)|class|A map frame that holds the axes, the layers and the decorations.|
|[carto.GeometryStyles](/docs/UserGuide/carto/GeometryStyles.html)|class|Style table of vector geometries: polygons, lines and points.|
|[carto.TextStyles](/docs/UserGuide/carto/TextStyles.html)|class|Style table of texts: font, color, size and position.|
|[carto.appearance](/docs/UserGuide/carto/appearance/Appearance.html)|module|Build and register map appearances: MapAppearanceBase, register_appearance.|
|[carto.inres.Composs](/docs/UserGuide/carto/appearance/Composs.html)|const|Built-in compass appearances: Arrow, Bullseye, Chevron, Cross, Dial, Needle, Rose, Star.|
|[carto.inres.ScaleBar](/docs/UserGuide/carto/appearance/ScaleBar.html)|const|Built-in scale bar appearances: Ticks, Alternating, DoubleAlternating, Hollow, Stepped, Division, DoubleDivision.|
|[carto.inres.MarkerPath](/docs/UserGuide/carto/inres/MarkerPath.html)|const|Built-in marker shapes: Flower, Gear, Heart, Infinity, Pin, Spiral, Star.|
|[carto.inres.WorldLayer](/docs/UserGuide/carto/inres/WorldLayer.html)|const|World base layers: Country, Land, Ocean, River and Lake.|
|[carto.inres.WorldDataset](/docs/UserGuide/carto/inres/WorldDataset.html)|const|World base datasets: DEM and NaturalEarth.|

## Example

```python
from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds = [72, 16, 136, 54])
pv = mf.add_vector(inres.WorldLayer.Country)
gl = mf.add_graticule(lon_range = range(70, 140, 15),
                      lat_range = range(15, 60, 10))
tk = gl.set_ticks()
lb = gl.set_labels()
print(mf, len(pv.info))
print(sorted(tk['bottom'])[:3])
```

```text
<MapFrame:WGS 84> 22
[85, 100, 115]
```
