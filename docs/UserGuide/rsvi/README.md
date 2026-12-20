---
title: Contents
date: 2026-12-21
---

`gma.rsvi.index` turns reflectance bands into vegetation, water, built-up and drought indices. Every function takes the band values as arrays, lists or scalars, applies the formula on them element by element, and returns an array of the same shape, so a whole raster band stack can go in at once.

|Item|Type|Description|
|---|---|---|
|[rsvi.index.BRI](/docs/UserGuide/rsvi/BRI.html)|function|Calculate the Band Ratio Index.|
|[rsvi.index.CI](/docs/UserGuide/rsvi/CI.html)|function|Calculate the Chlorophyll Index.|
|[rsvi.index.CIGreen](/docs/UserGuide/rsvi/CIGreen.html)|function|Calculate the Green Chlorophyll Index.|
|[rsvi.index.CIRedEdge](/docs/UserGuide/rsvi/CIRedEdge.html)|function|Calculate the Red-Edge Chlorophyll Index.|
|[rsvi.index.CMI](/docs/UserGuide/rsvi/CMI.html)|function|Calculate the Combustible Material Index.|
|[rsvi.index.CRI](/docs/UserGuide/rsvi/CRI.html)|function|Calculate the Chlorophyll Reflectance Index.|
|[rsvi.index.EVI](/docs/UserGuide/rsvi/EVI.html)|function|Calculate the Enhanced Vegetation Index.|
|[rsvi.index.EVI2](/docs/UserGuide/rsvi/EVI2.html)|function|Calculate the Two-Band Enhanced Vegetation Index.|
|[rsvi.index.GI](/docs/UserGuide/rsvi/GI.html)|function|Calculate the Greenness Index.|
|[rsvi.index.MNDWI](/docs/UserGuide/rsvi/MNDWI.html)|function|Calculate the Modified Normalized Difference Water Index.|
|[rsvi.index.NDBI](/docs/UserGuide/rsvi/NDBI.html)|function|Calculate the Normalized Difference Building Index.|
|[rsvi.index.NDMI](/docs/UserGuide/rsvi/NDMI.html)|function|Calculate the Normalized Difference Moisture Index.|
|[rsvi.index.NDVI](/docs/UserGuide/rsvi/NDVI.html)|function|Calculate the Normalized Difference Vegetation Index.|
|[rsvi.index.NDWI](/docs/UserGuide/rsvi/NDWI.html)|function|Calculate the Normalized Difference Water Index.|
|[rsvi.index.SAVI](/docs/UserGuide/rsvi/SAVI.html)|function|Calculate the Soil Adjusted Vegetation Index.|
|[rsvi.index.TVDI](/docs/UserGuide/rsvi/TVDI.html)|function|Calculate the Temperature Vegetation Drought Index.|
|[rsvi.index.VSWI](/docs/UserGuide/rsvi/VSWI.html)|function|Calculate the Vegetation Supply Water Index.|

## Example

```python
from gma.rsvi import index

red = [0.08, 0.12, 0.20, 0.30, 0.42]
nir = [0.32, 0.45, 0.58, 0.66, 0.71]
print(index.NDVI(red, nir).round(3))
print(index.SAVI(red, nir).round(3))
```

```text
[0.6   0.579 0.487 0.375 0.257]
[0.4   0.463 0.445 0.37  0.267]
```
