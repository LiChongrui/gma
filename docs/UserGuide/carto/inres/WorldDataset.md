---
title: WorldDataset
date: 2026-12-20
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.inres.WorldDataset</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[instance] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">WorldDataset</span></span>

<p>The built-in world base datasets of gma. Each member is a property that opens</p>
<p>a raster with <code>open_raster</code>, so it can be given to</p>
<p><code>MapFrame.add_raster</code> directly.</p>
<p>Main entry: <code>from gma.carto import inres</code>.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Members:</p>
<p style="margin-left: 2em;"><b>DEM</b>: <code style="text-indent: 0em;">Dataset</code>. </p>
<p style="margin-left: 4em;">GMA_World_DEM_GEBCO, a single band global elevation, 900 x 1800 cells.</p>
<p style="margin-left: 2em;"><b>NaturalEarth</b>: <code style="text-indent: 0em;">Dataset</code>. </p>
<p style="margin-left: 4em;">GMA_World_NaturalEarth, three bands of cross-blended hypsometric tints,</p>
<p style="margin-left: 4em;">3600 x 1800 cells.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.carto import inres

dem = inres.WorldDataset.DEM
tint = inres.WorldDataset.NaturalEarth
print(dem.name, dem.shape)
print(tint.name, tint.shape)
```

```text
GMA_World_DEM_GEBCO (1, 900, 1800)
GMA_World_NaturalEarth (3, 1800, 3600)
```
