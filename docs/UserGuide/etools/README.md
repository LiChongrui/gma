---
title: Contents
date: 2026-12-21
---

`gma.etools` runs the operations that act on a raster file as a whole: the terrain derivatives of a DEM, the mosaicking and merging of many files, the pansharpening of a low resolution colour image with a high resolution panchromatic one, and the translation between formats.

A function takes a file path or a `Dataset` and writes a new one, returning the opened result; the terrain functions read the DEM, compute the derivative and hand back a raster of the same grid, so they chain without an intermediate file.

|Item|Type|Description|
|---|---|---|
|[etools.slope](/docs/UserGuide/etools/slope.html)|function|Calculate slope from any supported DEM raster file.|
|[etools.aspect](/docs/UserGuide/etools/aspect.html)|function|Calculate aspect from any supported DEM raster file.|
|[etools.hillshade](/docs/UserGuide/etools/hillshade.html)|function|Calculate hillshade from any supported DEM raster file.|
|[etools.roughness](/docs/UserGuide/etools/roughness.html)|function|Calculate roughness from any supported DEM raster file.|
|[etools.tpi](/docs/UserGuide/etools/tpi.html)|function|Calculate the Topographic Position Index from any supported DEM raster file.|
|[etools.tri](/docs/UserGuide/etools/tri.html)|function|Calculate the Terrain Ruggedness Index from any supported DEM raster file.|
|[etools.merge](/docs/UserGuide/etools/merge.html)|function|Merge all layers.|
|[etools.mosaic](/docs/UserGuide/etools/mosaic.html)|function|Combine multiple raster datasets into a new raster dataset.|
|[etools.pansharpen](/docs/UserGuide/etools/pansharpen.html)|function|Fusion of panchromatic and multispectral images based on Pansharpen method.|
|[etools.orthorectification](/docs/UserGuide/etools/orthorectification.html)|function|Orthorectify the image based on rational polynomial coefficients (RPC).|
|[etools.translate](/docs/UserGuide/etools/translate.html)|function|Geographic data translate.|
|[etools.list_dir](/docs/UserGuide/etools/list_dir.html)|function|List all files or dirs.|
|[etools.read](/docs/UserGuide/etools/read.html)|function|Read a data file as bytes.|
|[etools.progress_fun](/docs/UserGuide/etools/progress_fun.html)|function|Show the progress of a given ratio in one line.|

## Example

```python
from gma import etools, sample_data

dem = sample_data.path('dem')
slope = etools.slope(dem, 'slope.tif')
aspect = etools.aspect(dem, 'aspect.tif')
print(slope.shape, aspect.shape)
```

```text
(1, 120, 120) (1, 120, 120)
```
